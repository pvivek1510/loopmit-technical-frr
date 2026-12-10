"""Run matched cover, switch-penalty and gap tests on the saved Ghat samples."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
import argparse
import json
from pathlib import Path

import numpy as np
import scipy

from native_resolution_ghat_optimization import solve

DATA = Path(__file__).resolve().parents[1] / "outputs" / "corridor_study"
SOURCE = "ghat_lateral_candidate_300m.json"
RESULTS = DATA / "ghat_transition_controlled_sensitivity.json"
GAP_NODES = (195, 196, 197)
TIME_LIMIT_S = 120


def run_case(inputs):
    ground, spacing_km, cover, penalty, close_gap = inputs
    result = solve(
        ground, spacing_km, time_limit=TIME_LIMIT_S, max_cover=cover,
        max_support=40, ordinary_endpoints=True, minimum_centreline_elevation_m=0,
        switch_penalty_km=penalty, forced_covered_indices=GAP_NODES if close_gap else (),
        relative_gap=0,
    )
    if result["status"] != 2:
        if result["status"] != 0 or not result.get("independent_check"):
            raise RuntimeError(f"Unresolved case {cover, penalty, close_gap}: {result['message']}")
        flags = np.asarray(result["covered_flags"], dtype=bool)
        if flags[0] or flags[-1] or (close_gap and not flags[list(GAP_NODES)].all()):
            raise RuntimeError(f"Mode constraints failed for {cover, penalty, close_gap}")
        tube = np.asarray(result["tube_m"])
        result["maximum_actual_cover_m"] = float(max(ground[flags] - tube[flags] - 2))
    return {
        "maximum_roof_cover_m": cover,
        "switch_penalty_km_equivalent": penalty,
        "gap_forced_covered": close_gap,
        **result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=RESULTS)
    parser.add_argument("--check", action="store_true", help="Compare with archived outcomes")
    args = parser.parse_args()
    source = json.loads((DATA / SOURCE).read_text())
    ground = np.array(source["ground_m"])
    spacing_km = source["node_spacing_km"]
    cases = [(ground, spacing_km, *case) for case in product(
        (300, 320, 330, 340), (2, 10), (False, True)
    )]
    rows = []
    with ProcessPoolExecutor(max_workers=4) as pool:
        for row in pool.map(run_case, cases):
            rows.append(row)
            print(row["maximum_roof_cover_m"], row["switch_penalty_km_equivalent"],
                  row["gap_forced_covered"], row["status"],
                  row.get("covered_node_count"), row.get("mode_changes"), flush=True)

    evidence = {
        "sample_source": SOURCE,
        "sample_count": len(ground),
        "spacing_km": spacing_km,
        "forced_gap_indices_zero_based": list(GAP_NODES),
        "forced_gap_chainages_km_from_test_start": [round(i * spacing_km, 1) for i in GAP_NODES],
        "fixed_constraints": {
            "minimum_roof_cover_m": 10,
            "maximum_cut_m": 10,
            "maximum_support_m": 40,
            "tube_outer_radius_m": 2,
            "reference_speed_km_h": 700,
            "maximum_absolute_grade_percent": 10,
            "upward_acceleration_limit_g": 0.06,
            "downward_acceleration_limit_g": 0.12,
            "minimum_centreline_elevation_m": 0,
            "ordinary_endpoints": True,
        },
        "solver": {"scipy": scipy.__version__, "relative_gap_target": 0,
                   "time_limit_s_per_case": TIME_LIMIT_S},
        "rows": rows,
    }
    if args.check:
        keys = ("maximum_roof_cover_m", "switch_penalty_km_equivalent",
                "gap_forced_covered", "status", "covered_node_count", "mode_changes")
        archived = json.loads(RESULTS.read_text())["rows"]
        expected = [tuple(row.get(key) for key in keys) for row in archived]
        actual = [tuple(row.get(key) for key in keys) for row in rows]
        if actual != expected:
            raise RuntimeError("Controlled sensitivity outcomes differ from the archive")
        print(f"All {len(rows)} controlled outcomes match the archive.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evidence, indent=2) + "\n")


if __name__ == "__main__":
    main()
