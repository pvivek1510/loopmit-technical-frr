import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path

out=Path(__file__).resolve().parents[1]/'outputs'/'corridor_study'/'work_envelopes.png'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
fig,axes=plt.subplots(1,2,figsize=(11.5,5.2),layout='constrained')
ink='#252a2d'; orange='#b45136'; blue='#37657a'
for ax in axes:
    ax.axhline(0,color=ink,lw=1.8)
    ax.text(.5,0,'SAMPLED GROUND',ha='center',va='bottom',fontsize=9,color=ink,transform=ax.get_yaxis_transform())
    ax.set_xlim(0,1); ax.set_xticks([])
    ax.set_ylabel('Tube-centre height relative to ground (m)')
    ax.spines[['top','right','bottom']].set_visible(False)
axes[0].axhspan(-8,42,color=blue,alpha=.19)
axes[0].axhline(-8,color=blue,lw=1.5,ls='--')
axes[0].axhline(42,color=blue,lw=1.5,ls='--')
axes[0].text(.05,32,'Up to 40 m support allowance\n+ 2 m tube radius',color=blue,va='center')
axes[0].text(.05,-5,'Up to 10 m cut allowance\n− 2 m tube radius',color=blue,va='center')
axes[0].set_ylim(-17,52); axes[0].set_yticks([-8,0,42]); axes[0].set_title('A  Ordinary envelope',loc='left',weight='bold',pad=15)
axes[1].axhspan(-202,-12,color=orange,alpha=.19)
axes[1].axhline(-12,color=orange,lw=1.5,ls='--')
axes[1].axhline(-202,color=orange,lw=1.5,ls='--')
axes[1].text(.05,-45,'At least 10 m roof cover\n+ 2 m tube radius',color=orange,va='center')
axes[1].text(.05,-176,'200 m test ceiling for roof cover\n+ 2 m tube radius',color=orange,va='center')
axes[1].set_ylim(-220,18); axes[1].set_yticks([-202,-12,0]); axes[1].set_title('B  Covered envelope at D = 200 m',loc='left',weight='bold',pad=15)
fig.suptitle('Allowed tube-centre elevations at a terrain sample',weight='bold',fontsize=16,color=ink)
fig.text(.5,-.015,'Bands show study assumptions, not designed structures. Panels use different vertical scales.',ha='center',fontsize=9,color='#596166')
out.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(out,dpi=180,bbox_inches='tight',facecolor='white')
print(out)
