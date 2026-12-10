"""Check headline FRR numbers against the submitted saved outputs."""
from pathlib import Path
import csv, json
root = Path(__file__).resolve().parent
terrain = list(csv.DictReader((root/'outputs/india_terrain/terrain_class_summary.csv').open()))
assert sum(int(r['cells']) for r in terrain) == 2798631
assert [float(r['area_share_percent']) for r in terrain] == [57.76,19.23,8.09,14.92]
manifest = list(csv.DictReader((root/'outputs/india_terrain/tile_manifest.csv').open()))
assert len(manifest) == 373 and all(r['status'] == 'ok' for r in manifest)
labels = list(csv.DictReader((root/'outputs/ml_india_audit/national_label_counts.csv').open()))
assert sum(int(r['ways']) for r in labels) == 55950
metrics = list(csv.DictReader((root/'outputs/ml_india_audit/geographic_holdout_metrics.csv').open()))
central = next(r for r in metrics if r['holdout']=='central' and r['features']=='terrain_geometry' and r['model']=='forest' and r['class']=='tunnel')
assert round(float(central['precision']),3)==0.093
assert round(float(central['recall']),3)==0.111
audit=json.loads((root/'outputs/corridor_study/native_dem_mixed_profile_audit.json').read_text())['rows']
assert [r['assigned_mode_envelope_violations'] for r in audit]==[114,130]
shift=json.loads((root/'outputs/corridor_study/ghat_lateral_candidate_300m.json').read_text())
assert shift['status']==0 and shift['independent_check'] and shift['covered_node_count']==153 and shift['mode_changes']==6
variants=json.loads((root/'outputs/corridor_study/ghat_lateral_alternatives.json').read_text())['rows']
assert len(variants)==34
low=json.loads((root/'outputs/corridor_study/low_relief_near_surface_profiles.json').read_text())['results']
west=next(r for r in low if r['section']=='western_low_relief' and r['spacing_km']==0.1 and r['max_cut_m']==10 and r['max_support_m']==40)
east=next(r for r in low if r['section']=='inland_low_relief' and r['spacing_km']==0.1 and r['max_cut_m']==10 and r['max_support_m']==40)
assert round(west['mean_abs_departure_m'],2)==1.15 and round(east['mean_abs_departure_m'],2)==0.84
print('All headline numerical checks passed against submitted outputs.')
