"""Render compact vector figures from the packaged FRR audit outputs."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

DATA = Path(__file__).resolve().parents[1] / "outputs"
INK, TEAL, BLUE, ORANGE, PURPLE, GREEN = (
    "#14283A", "#007D80", "#2463A6", "#B94F1B", "#7747A2", "#53754A"
)


def read(name):
    return json.loads((DATA / "corridor_study" / (name + ".json")).read_text())


def chart(output_dir, name, height=225):
    return Canvas(str(output_dir / (name + ".pdf")), pagesize=(448, height))


def label(c, x, y, s, color=INK, size=11, align="left", bold=False):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    {"left": c.drawString, "center": c.drawCentredString,
     "right": c.drawRightString}[align](x, y, str(s))


def rect(c, x, y, w, h, color):
    c.setFillColor(HexColor(color))
    c.rect(x, y, w, h, fill=1, stroke=0)


def line(c, x, y, color, dashed=False):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(1.5)
    c.setDash(4, 3) if dashed else c.setDash()
    p = c.beginPath()
    p.moveTo(x[0], y[0])
    for a, b in zip(x[1:], y[1:]):
        p.lineTo(a, b)
    c.drawPath(p)
    c.setDash()


def axes(c, x, y, w, h, xt, yt, xlabel):
    rect(c, x, y, w, h, "#F2F7F8")
    X = lambda a: x + w*(np.asarray(a)-xt[0])/(xt[-1]-xt[0])
    Y = lambda a: y + h*(np.asarray(a)-yt[0])/(yt[-1]-yt[0])
    for v in yt:
        line(c, [x, x+w], [Y(v), Y(v)], "#D7E2E8")
        label(c, x-6, Y(v)-4, v, align="right")
    for v in xt:
        label(c, X(v), y-16, v, align="center")
    if xlabel:
        label(c, x+w/2, y-33, xlabel, align="center")
    return X, Y


def dot(c, x, y, color, radius=4):
    c.setFillColor(HexColor(color))
    c.circle(x, y, radius, fill=1, stroke=0)


def rail(output_dir):
    c = chart(output_dir, "figure_rail", 209)
    with (DATA / "ml_india_audit/geographic_holdout_metrics.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    for i, metric in enumerate(("precision", "recall")):
        x = 36 + 219*i
        X, Y = axes(c, x, 52, 158, 110, [0, 1, 2], [0, 25, 50, 75, 100], "")
        rect(c, x-9, 28, 176, 23, "#FFFFFF")
        label(c, x, 182, "Tunnel " + metric + " (%)", bold=True)
        for j, band in enumerate(("West", "Central", "East")):
            label(c, X(j), 33, band, align="center")
            for k, model in enumerate(("logistic", "forest")):
                row = next(r for r in rows if r["holdout"] == band.lower() and
                           r["class"] == "tunnel" and r["model"] == model and
                           r["features"] == "terrain_geometry")
                dot(c, X(j) + [-5, 5][k], Y(100*float(row[metric])), [ORANGE, TEAL][k])
    label(c, 40, 9, "Logistic regression", ORANGE)
    label(c, 250, 9, "Random forest", TEAL)
    c.save()


def audit(output_dir):
    c = chart(output_dir, "figure_native_audit", 206)
    rows = read("native_dem_mixed_profile_audit")["rows"]
    label(c, 8, 186, "100 m audit of coarse Ghat profiles", bold=True)
    for i, (tag, key, color) in enumerate((
        ("Outside assigned envelope", "assigned_mode_envelope_violations", ORANGE),
        ("Outside both envelopes", "either_mode_envelope_violations", PURPLE),
    )):
        y = 153-i*77
        label(c, 8, y, tag, color, bold=True)
        for j, row in enumerate(rows):
            yy = y-24-j*20
            label(c, 12, yy+1, ["Western", "Inland"][j])
            rect(c, 79, yy, 279, 11, "#E8EFF2")
            n = row[key]
            rect(c, 79, yy, 279*n/301, 11, color)
            label(c, 369, yy+1, f"{n} / 301")
    label(c, 8, 7, "Each bar uses the full sample count as its denominator.")
    c.save()


def shifted(output_dir):
    row = read("ghat_lateral_candidate_300m")
    s = np.arange(row["sample_count"])*row["node_spacing_km"]
    g = np.asarray(row["ground_m"])
    z = np.asarray(row["tube_m"])
    flags = np.asarray(row["covered_flags"], dtype=bool)
    c = chart(output_dir, "figure_shifted")
    X, Y = axes(c, 52, 45, 382, 130, [0, 5, 10, 15, 20, 25, 30],
                [0, 200, 400, 600, 800], "Window chainage (km)")
    label(c, 10, 192, "Elevation (m)", bold=True)
    label(c, 124, 192, "Sampled surface", GREEN)
    label(c, 230, 192, "Tube centreline", BLUE)
    label(c, 338, 192, "Covered flags", PURPLE)
    for t in s[flags]:
        rect(c, X(t-.05), 45, X(.1)-X(0)+.1, 130, "#E7D9F2")
    line(c, X(s), Y(g), GREEN)
    line(c, X(s), Y(z), BLUE)
    c.save()
    c = chart(output_dir, "figure_geometry", 248)
    ds = row["node_spacing_km"]*1000
    grade = 100*np.diff(z)/ds
    accel = (700/3.6)**2*np.diff(z, n=2)/(ds**2*9.81)
    for y, ticks, values, ss, tit, bounds, color in (
        (154, [-10, -5, 0, 5, 10], grade, (s[1:]+s[:-1])/2, "Grade (%)", [-10, 10], BLUE),
        (44, [-.12, -.06, 0, .06], accel, s[1:-1], "Vertical acceleration (g)", [-.12, .06], TEAL),
    ):
        X, Y = axes(c, 52, y, 382, 62, [0, 5, 10, 15, 20, 25, 30], ticks,
                    "Window chainage (km)" if y == 44 else "")
        label(c, 52, y+75, tit, color, bold=True)
        for b in bounds:
            line(c, [52, 434], [Y(b), Y(b)], ORANGE, True)
        line(c, X(ss), Y(values), color)
    c.save()


def transitions(output_dir):
    c = chart(output_dir, "figure_transitions", 245)
    data = read("ghat_mode_transition_sensitivity")
    rows = data["rows"]
    stress = next(r for r in data["forced_gap_tests"] if r["maximum_roof_cover_m"] == 340)
    X, _ = axes(c, 111, 45, 326, 152, [0, 5, 10, 15, 20, 25, 30], [0, 1], "Window chainage (km)")
    rect(c, 85, 39, 24, 170, "#FFFFFF")
    label(c, 9, 222, "Cover ceiling / switch penalty", bold=True)
    label(c, 268, 222, "Covered groups along the window", PURPLE)
    cases = [(f"300 m / {r['switch_penalty_km_equivalent']} km-eq.", r["covered_groups_km"], PURPLE)
             for r in rows[:3]]
    cases.append(("340 m / gap closed", stress["groups_km"], ORANGE))
    for i, (name, groups, color) in enumerate(cases):
        y = 170 - 34*i
        label(c, 9, y+1, name)
        rect(c, 111, y, 326, 12, "#DFE9ED")
        for a, b in groups:
            rect(c, X(a), y, X(b)-X(a), 12, color)
    c.save()


def low_relief(output_dir):
    c = chart(output_dir, "figure_low_relief", 183)
    data = read("low_relief_near_surface_profiles")["results"]
    X, Y = axes(c, 44, 43, 386, 98, [0, 5, 10, 15, 20, 25, 30], [-8, -4, 0, 4, 8],
                "Window chainage (km)")
    label(c, 7, 162, "Departure from target (m)", bold=True)
    for name, color, xx in [("western", BLUE, 185), ("inland", TEAL, 322)]:
        r = next(r for r in data if r["section"].startswith(name) and
                 r["spacing_km"] == .1 and r["max_cut_m"] == 10)
        s = np.arange(r["sample_count"])*r["spacing_km"]
        delta = np.asarray(r["tube_m"])-np.asarray(r["ground_m"])-3
        line(c, X(s), Y(delta), color, dashed=name == "inland")
        label(c, xx, 162, name.capitalize(), color)
    c.save()


def route_search(output_dir):
    c = chart(output_dir, "figure_route_search", 225)
    rows = read("ghat_lateral_alternatives")["rows"]
    X, Y = axes(c, 55, 43, 370, 134, [0, 20, 40, 60, 80, 100],
                [400, 600, 800, 1000, 1200], "Approximate minimum radius (km)")
    label(c, 9, 202, "Sampled relief (m)", bold=True)
    label(c, 162, 202, "Western", BLUE)
    label(c, 226, 202, "Inland", TEAL)
    label(c, 289, 202, "25.69 km threshold", ORANGE)
    line(c, [X(25.69)]*2, [43, 177], ORANGE, True)
    for r in rows:
        xx = X(r["approx_min_horizontal_radius_window_km"])
        yy = Y(r["native_ground_relief_m"])
        color = BLUE if r["spine"].startswith("western") else TEAL
        dot(c, xx, yy, color)
        if r["cover300_feasible"]:
            c.setStrokeColor(HexColor(PURPLE))
            c.circle(xx, yy, 8, fill=0, stroke=1)
            label(c, xx+11, yy-4, "300 m solution", PURPLE)
    c.save()


def envelopes(output_dir):
    c = chart(output_dir, "figure_envelopes", 190)
    X, _ = axes(c, 121, 47, 311, 108, [-350, -280, -210, -140, -70, 0, 50], [0, 1],
                "Tube centreline relative to sampled surface (m)")
    rect(c, 100, 43, 20, 118, "#FFFFFF")
    for i, (title, lo, hi, color) in enumerate((
        ("Ordinary work", -8, 42, TEAL),
        ("Covered / 200 m", -202, -12, BLUE),
        ("Covered / 300 m", -302, -12, PURPLE),
        ("Covered / 340 m", -342, -12, ORANGE),
    )):
        y = 139-i*25
        label(c, 6, y, title, color)
        rect(c, X(lo), y-2, X(hi)-X(lo), 10, color)
    label(c, 6, 173, "Admissible intervals by roof-cover ceiling", bold=True)
    line(c, [X(0)]*2, [47, 155], INK, True)
    c.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="Directory for the eight figure PDFs")
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    for render in (rail, audit, shifted, transitions, low_relief, route_search, envelopes):
        render(output_dir)


if __name__ == "__main__":
    main()
