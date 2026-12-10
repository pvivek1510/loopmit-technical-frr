"""Audit the compact FRR evidence archive without changing saved results."""
import ast
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
from math import isclose, isfinite, pi
import subprocess
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
CORRIDOR = OUTPUTS / "corridor_study"
ML = OUTPUTS / "ml_india_audit"


def read_json(name):
    return json.loads((CORRIDOR / (name + ".json")).read_text())


def rows(path):
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            assert None not in row and all(value is not None for value in row.values()), path
            yield row


def metric_checks():
    audited = Counter()
    way_ids = set()
    for row in rows(ML / "national_features.csv"):
        way = int(row["osm_way_id"])
        assert way not in way_ids
        way_ids.add(way)
        lat, lon, length = (float(row[k]) for k in ("lat", "lon", "length_km"))
        assert -90 <= lat <= 90 and -180 <= lon <= 180 and length > 0
        band = "west" if lon <= 76 else "central" if lon <= 83 else "east"
        audited[band, row["label"]] += 1
        start, end, delta, grade, bearing = (float(row[k]) for k in (
            "elevation_start", "elevation_end", "elev_change_abs",
            "mean_grade_abs", "bearing_change_abs"))
        if isfinite(start) and isfinite(end):
            assert isclose(abs(end-start), delta, abs_tol=1e-8)
            assert isclose(100*delta/max(length*1000, 1), grade, abs_tol=1e-8)
        assert 0 <= bearing <= pi
    assert len(way_ids) == 55_950
    labels = Counter()
    for (_, label), count in audited.items():
        labels[label] += count
    assert labels == {"tunnel": 711, "bridge_tagged": 19350, "surface_proxy": 35889}

    scores = list(rows(ML / "geographic_holdout_metrics.csv"))
    groups = defaultdict(list)
    printed = (ML / "evaluation_stdout.txt").read_text().splitlines()[2:]
    assert len(scores) == len(printed) == 36
    for row, printed_row in zip(scores, printed):
        band, features, model, bal, label, precision, recall, f1, support = printed_row.split()
        assert (band, features, model, label) == tuple(row[k] for k in (
            "holdout", "features", "model", "class"))
        p, r, f, b = (float(row[k]) for k in ("precision", "recall", "f1", "balanced_accuracy"))
        assert all(0 <= x <= 1 for x in (p, r, f, b))
        assert int(float(support)) == int(float(row["support"])) == audited[band, label]
        assert all(isclose(x, float(y), abs_tol=5.1e-7) for x, y in (
            (p, precision), (r, recall), (f, f1), (b, bal)))
        assert isclose(f, 2*p*r/(p+r) if p+r else 0, abs_tol=1e-12)
        groups[band, features, model].append((r, b))
    assert len(groups) == 12
    for group in groups.values():
        assert len(group) == 3
        assert isclose(sum(x[0] for x in group)/3, group[0][1], abs_tol=1e-12)
    return len(way_ids), len(scores)


def profile_checks(row, spacing, cut, support, cover=None, flag_key="covered_flags"):
    ground = np.array(row["ground_m"], dtype=float)
    tube = np.array(row["tube_m"], dtype=float)
    assert ground.shape == tube.shape and np.isfinite(ground).all() and np.isfinite(tube).all()
    flags = np.array(row[flag_key], dtype=bool) if cover is not None else np.zeros(len(tube), bool)
    assert flags.shape == tube.shape
    offset = tube-ground
    assert ((offset[~flags] >= 2-cut-1e-5) & (offset[~flags] <= 2+support+1e-5)).all()
    if cover is not None:
        assert ((offset[flags] >= -cover-2-1e-5) & (offset[flags] <= -12+1e-5)).all()
    ds = spacing*1000
    grade = np.diff(tube)/ds
    acceleration = (700/3.6)**2*np.diff(tube, n=2)/(ds*ds*9.81)
    assert max(abs(grade)) <= .1000001
    assert min(acceleration) >= -.1200001 and max(acceleration) <= .0600001
    return tube, ground, flags


def corridor_checks():
    for filename in ("candidate_curve_geometries", "terminal_area_curve_geometries"):
        for key, data in read_json(filename).items():
            s = np.array(data["distance_km"])
            assert np.all(np.diff(s) > 0)
            assert len(s) == len(data["lon"]) == len(data["lat"]) == len(data["ground_m"])
            assert np.isfinite(data["lat"]).all() and np.isfinite(data["lon"]).all(), key

    for case in read_json("mixed_ghat_feasibility")["results"]:
        _, _, flags = profile_checks(case, 1, 10, 40, 200, "covered_ground_flags")
        assert flags.sum() == case["covered_ground_samples_1km"]
        assert np.count_nonzero(np.diff(flags)) == case["mode_changes"]
    for case in read_json("native_resolution_ghat_optimization")["results"]:
        if case["maximum_roof_cover_m"] == 200:
            assert case["status"] == 2
        if case["status"] == 0:
            _, _, flags = profile_checks(case, case["node_spacing_km"], 10,
                                         case["maximum_support_m"], case["maximum_roof_cover_m"])
            assert flags.sum() == case["covered_node_count"]
            assert np.count_nonzero(np.diff(flags)) == case["mode_changes"]

    shift = read_json("ghat_lateral_candidate_300m")
    tube, ground, flags = profile_checks(shift, .1, 10, 40, 300)
    assert (len(flags), flags.sum(), np.count_nonzero(np.diff(flags))) == (295, 153, 6)
    assert round(max((ground-tube-2)[flags])) == 291
    search = read_json("ghat_lateral_alternatives")["rows"]
    assert len(search) == 34
    assert sum(case["offset_amplitude_km"] == 0 for case in search) == 2
    passed = [case for case in search if case["approx_min_horizontal_radius_window_km"] >= 25.69]
    assert len(passed) == 28 and sum(bool(case["cover300_feasible"]) for case in passed) == 1
    assert all(case["cover200_status"] == 2 and not case["cover200_feasible"] for case in search)
    rejected = [case for case in search if case not in passed]
    assert all(case["cover300_status"] is None for case in rejected)

    terminal = read_json("terminal_area_curve_screen")["results"]
    assert [(r["length_km"], r["minimum_radius_km"]) for r in terminal] == [
        (887.0, 66.83), (880.9, 105.23), (1022.0, 46.12), (1015.4, 56.73)]
    city = read_json("candidate_landmask_audit")
    lengths = [entry["sampled_length_km"] for geometry in city.values() for entry in geometry["spans"]]
    terminal_lengths = [entry["sampled_length_km"] for r in terminal for entry in r["outside_land_mask_spans"]]
    assert (min(lengths), max(lengths)) == (3.11, 5.64)
    assert (min(terminal_lengths), max(terminal_lengths)) == (2.92, 5.89)

    transitions = read_json("ghat_mode_transition_sensitivity")
    assert [(r["covered_nodes"], r["mode_changes"]) for r in transitions["rows"]] == [
        (89, 12), (94, 10), (153, 6), (153, 6), (153, 6), (153, 6)]
    cases = {r["maximum_roof_cover_m"]: r for r in transitions["forced_gap_tests"]}
    assert [cases[d]["status"] for d in (300, 320, 330, 340)] == [2, 2, 2, 0]
    assert (cases[340]["covered_nodes"], cases[340]["mode_changes"]) == (207, 2)
    assert len(cases[340]["groups_km"]) == 1

    controlled = read_json("ghat_transition_controlled_sensitivity")
    gap = controlled["forced_gap_indices_zero_based"]
    assert gap == [195, 196, 197] and controlled["sample_count"] == 295
    assert controlled["spacing_km"] == .1
    matched = {(r["maximum_roof_cover_m"], r["switch_penalty_km_equivalent"],
                r["gap_forced_covered"]): r for r in controlled["rows"]}
    expected = {
        300: [(153, 6), (153, 6), None, None],
        320: [(153, 6), (200, 4), None, None],
        330: [(153, 6), (200, 4), None, None],
        340: [(207, 2), (207, 2), (207, 2), (207, 2)],
    }
    assert len(matched) == len(controlled["rows"]) == 16
    for ceiling, outcomes in expected.items():
        for (forced, penalty), counts in zip(
            ((False, 2), (False, 10), (True, 2), (True, 10)), outcomes
        ):
            row = matched[ceiling, penalty, forced]
            if counts is None:
                assert row["status"] == 2 and "tube_m" not in row
                continue
            assert row["status"] == 0 and row["independent_check"]
            tube, ground, flags = profile_checks(
                {**row, "ground_m": shift["ground_m"]}, .1, 10, 40, ceiling
            )
            assert min(tube) >= -1e-6 and not (flags[0] or flags[-1])
            assert (flags.sum(), np.count_nonzero(np.diff(flags))) == counts
            assert (row["covered_node_count"], row["mode_changes"]) == counts
            assert np.all(flags[gap] == (ceiling == 340))
            assert isclose(max((ground-tube-2)[flags]), row["maximum_actual_cover_m"])

    low = read_json("low_relief_near_surface_profiles")["results"]
    assert len(low) == 12
    for case in low:
        fails = case["section"] == "western_low_relief" and case["max_cut_m"] == 2
        assert case["status"] == (2 if fails else 0)
        if not fails:
            tube, ground, _ = profile_checks(
                case, case["spacing_km"], case["max_cut_m"], case["max_support_m"])
            residual = abs(tube-ground-3)
            assert isclose(residual.mean(), case["mean_abs_departure_m"], abs_tol=1e-8)
            assert isclose(residual.max(), case["max_abs_departure_m"], abs_tol=1e-8)
            assert isclose(residual.sum()*case["spacing_km"], case["l1_departure_m_km"], abs_tol=1e-8)


def main():
    python_files = list(ROOT.rglob("*.py"))
    json_files = list(OUTPUTS.rglob("*.json"))
    csv_files = list(OUTPUTS.rglob("*.csv"))
    for path in python_files:
        ast.parse(path.read_text(), filename=str(path))
    for path in json_files:
        json.loads(path.read_text())
    for path in csv_files:
        assert sum(1 for _ in rows(path)) > 0
    subprocess.run([sys.executable, str(ROOT / "verify_report_numbers.py")], check=True)
    terrain = OUTPUTS / "india_terrain"
    with Image.open(terrain / "terrain_class.tif") as raster:
        histogram = np.bincount(np.asarray(raster).ravel())
        assert list(histogram[1:]) == [int(r["cells"]) for r in rows(terrain / "terrain_class_summary.csv")]
    way_count, score_count = metric_checks()
    corridor_checks()
    print(f"Read {len(json_files)} JSON files, {len(csv_files)} CSV files and "
          f"{len(python_files)} Python sources. Verified {way_count:,} feature rows, "
          f"{score_count} model metrics and the report's sampled profile constraints.")


if __name__ == "__main__":
    main()
