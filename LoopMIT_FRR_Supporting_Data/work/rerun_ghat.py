"""Rerun key Ghat solver tests using the archived terrain samples."""

from pathlib import Path
import json

import numpy as np

from native_resolution_ghat_optimization import solve


DATA = Path(__file__).resolve().parents[1] / "outputs" / "corridor_study"


def read(name):
    return json.loads((DATA / f"{name}.json").read_text())


def check_native_baselines():
    rows = read("native_resolution_ghat_optimization")["results"]
    tests = [row for row in rows if row["maximum_roof_cover_m"] == 200]
    if len(tests) != 6:
        raise ValueError("Expected two original spines at three sample spacings.")

    for row in tests:
        spacing = row["node_spacing_km"]
        result = solve(np.asarray(row["ground_m"]), spacing, max_cover=200)
        if result["status"] != 2:
            raise RuntimeError(f"{row['spine']}, {spacing} km: {result['message']}")
        print(f"{row['spine']}, {spacing * 1000:g} m: infeasible at 200 m")


def check_shifted_spine():
    row = read("ghat_lateral_candidate_300m")
    ground = np.asarray(row["ground_m"])
    common = dict(ordinary_endpoints=True, minimum_centreline_elevation_m=0)
    shifted = solve(ground, .1, max_cover=300, **common)
    if shifted["status"] != 0 or not shifted.get("independent_check"):
        raise RuntimeError(shifted["message"])
    print(f"Shifted, 300 m: {shifted['covered_node_count']} covered nodes, "
          f"{shifted['mode_changes']} switches")

    for cover in (330, 340):
        result = solve(
            ground, .1, max_cover=cover, switch_penalty_km=10,
            forced_covered_indices=range(195, 198), **common,
        )
        expected = 2 if cover == 330 else 0
        if result["status"] != expected or (expected == 0 and not result.get("independent_check")):
            raise RuntimeError(f"Gap closed at {cover} m: {result['message']}")
        print(f"Forced gap, {cover} m: {'infeasible' if expected else 'feasible'}")


if __name__ == "__main__":
    check_native_baselines()
    check_shifted_spine()
