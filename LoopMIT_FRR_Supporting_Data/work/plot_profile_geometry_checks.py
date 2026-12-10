"""Plot sampled grade and vertical acceleration for the conditional shifted Ghat case."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'outputs/corridor_study/ghat_lateral_candidate_300m.json'
data = json.loads(source.read_text())
assert data['status'] == 0 and data['independent_check']
y = np.asarray(data['tube_m'], dtype=float)
flags = np.asarray(data['covered_flags'], dtype=bool)
ds = data['node_spacing_km'] * 1000.0
x = np.arange(len(y)) * data['node_spacing_km']
v = 700.0 / 3.6
g = 9.81
grade = 100.0 * np.diff(y) / ds
accel = v*v * np.diff(y, n=2) / (ds*ds*g)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titlesize':13,'axes.labelsize':11})
fig, axes = plt.subplots(2, 1, figsize=(11.4, 6.5), sharex=True, gridspec_kw={'hspace':.24})
fig.patch.set_facecolor('#F8F8F6')
for ax in axes:
    ax.set_facecolor('#F8F8F6')
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['bottom','left']].set_color('#5C626A')
    ax.grid(axis='y', color='#D6D7D5', linewidth=.6)
    ax.set_xlim(0, x[-1])
# Mark covered flags as a background category, not designed tunnel lengths.
starts = np.flatnonzero(np.r_[flags[0], flags[1:] & ~flags[:-1]])
ends = np.flatnonzero(np.r_[flags[:-1] & ~flags[1:], flags[-1]])
for ax in axes:
    for a,b in zip(starts,ends):
        ax.axvspan(x[a], x[b], color='#C84B31', alpha=.07, lw=0)
axes[0].plot((x[:-1]+x[1:])/2, grade, color='#1A1A1A', lw=1.5)
axes[0].axhline(10, color='#C84B31', lw=1.1, ls='--')
axes[0].axhline(-10, color='#C84B31', lw=1.1, ls='--')
axes[0].set_ylim(-12,12)
axes[0].set_ylabel('Tube grade (%)')
axes[0].set_title('Grade check', loc='left', pad=8, weight='bold')
axes[0].text(x[-1]-.2,10.35,'+10% limit',ha='right',va='bottom',color='#C84B31',fontsize=9)
axes[0].text(x[-1]-.2,-10.35,'−10% limit',ha='right',va='top',color='#C84B31',fontsize=9)
axes[1].plot(x[1:-1], accel, color='#1A1A1A', lw=1.4)
axes[1].axhline(.06, color='#C84B31', lw=1.1, ls='--')
axes[1].axhline(-.12, color='#C84B31', lw=1.1, ls='--')
axes[1].set_ylim(-.145,.085)
axes[1].set_ylabel('Sampled vertical acceleration / g')
axes[1].set_xlabel('Distance along tested Ghat section (km)')
axes[1].set_title('Vertical-acceleration check', loc='left', pad=8, weight='bold')
axes[1].text(x[-1]-.2,.064,'+0.06 g limit',ha='right',va='bottom',color='#C84B31',fontsize=9)
axes[1].text(x[-1]-.2,-.124,'−0.12 g limit',ha='right',va='top',color='#C84B31',fontsize=9)
fig.suptitle('Conditional shifted Ghat profile | checks at 100 m sample spacing', x=.10, y=.98, ha='left', fontsize=15, weight='bold', color='#1A1A1A')
fig.text(.10,.01,'Shaded intervals are covered-mode sample flags. This is a numerical screen, not a vehicle-dynamics or tunnel design.',fontsize=9,color='#5C626A')
fig.subplots_adjust(left=.10,right=.97,top=.88,bottom=.13)
out=ROOT/'outputs/corridor_study/profile_geometry_checks.png'
fig.savefig(out,dpi=190,facecolor=fig.get_facecolor())
print(out)
