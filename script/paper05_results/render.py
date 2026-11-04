"""Render saved CSV datasets only; no symbolic calculation is performed."""
import csv,hashlib,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch,FancyBboxPatch

COLORS=['#233b5d','#087e8b','#b14a31']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'savefig.facecolor':'white','figure.facecolor':'white'})

def save(fig,output,name):
    fig.savefig(output/(name+'.png'),dpi=180,bbox_inches='tight')
    plt.close(fig)

def render(data,output):
    data=Path(data);output=Path(output)
    manifest=json.loads((data/'manifest.json').read_text(encoding='utf-8'))
    for name,digest in manifest['files'].items():
        if hashlib.sha256((data/name).read_bytes()).hexdigest()!=digest:raise ValueError('Dataset hash mismatch: '+name)
    output.mkdir(parents=True,exist_ok=False)
    pulse=list(csv.DictReader((data/'pulse.csv').open(encoding='utf-8')))
    arr={k:np.array([float(row[k]) for row in pulse]) for k in pulse[0]}
    fig,axs=plt.subplots(1,2,figsize=(10.5,3.7),layout='constrained')
    axs[0].plot(arr['t'],arr['NY'],color=COLORS[1],label=r'$\mathcal{N}$')
    axs[0].plot(arr['t'],arr['Pontryagin'],color=COLORS[2],label=r'$\mathcal{P}$')
    axs[0].axhline(0,color='#aab2bd',lw=.7);axs[0].set(xlabel='Proper time t',ylabel='Local density',title='(a) Nonzero local densities');axs[0].legend(frameon=False)
    axs[1].plot(arr['t'],arr['Q_over_V3'],color=COLORS[1],label=r'$Q/V_3=6\eta$')
    axs[1].plot(arr['t'],arr['CS_over_V3'],color=COLORS[2],label=r'$\Phi$')
    axs[1].set(xlabel='Proper time t',ylabel='Slice primitive',title='(b) Equal values at both endpoints');axs[1].legend(frameon=False)
    for ax in axs:ax.grid(alpha=.18)
    save(fig,output,'fig2_dynamic_pulse')
    rows=list(csv.DictReader((data/'principal_blocks.csv').open(encoding='utf-8')))
    fig,axs=plt.subplots(1,3,figsize=(10.5,3.6),layout='constrained')
    for ax,name,title in zip(axs,['LC','EC_IRR','EC_TRACEFREE'],['LC-Weyl','Irreducible EC-Weyl','Ricci-tracefree EC']):
        vals=[]
        for block,n in [('acceleration_hessian',5),('torsion_velocity_hessian',2)]:
            vals.extend(float(next(row['value'] for row in rows if row['model']==name and row['alpha']=='1' and row['block']==block and row['row']==str(i) and row['col']==str(i))) for i in range(n))
        xs=np.arange(7);ax.bar(xs,vals,color=[COLORS[0]]*5+[COLORS[2]]*2,width=.72)
        ax.axhline(0,color='#202b3b',lw=.8);ax.set_xticks(xs,['1','2','3','4','5',r'$\eta$',r'$V$'])
        ax.set(ylim=(-28,8),title=title,xlabel='Shape accelerations | torsion velocities')
        ax.grid(axis='y',alpha=.15)
        for x,val in zip(xs,vals):ax.text(x,val+(1 if val>=0 else -1.4),str(int(val)),ha='center',va='bottom' if val>=0 else 'top',fontsize=9)
    axs[0].set_ylabel('Diagonal Hessian coefficient')
    save(fig,output,'fig3_principal_blocks')
    # Boundary geometry is a schematic, explicitly distinguished from numerical data.
    fig,ax=plt.subplots(figsize=(10.5,4.2));ax.set_xlim(0,10);ax.set_ylim(0,4);ax.axis('off')
    for x,label in [(1.4,r'$\Sigma_i\simeq S^3$'),(8.6,r'$\Sigma_f\simeq S^3$')]:
        ax.add_patch(FancyBboxPatch((x-.45,1.35),.9,1.65,boxstyle='round,pad=.06',fc='#e9f1f3',ec=COLORS[1],lw=1.6))
        ax.text(x,3.25,label,ha='center',fontsize=12)
    ax.plot([1.85,8.15],[1.55,1.55],color='#c4cbd4',lw=1.5);ax.plot([1.85,8.15],[2.8,2.8],color='#c4cbd4',lw=1.5)
    ax.add_patch(FancyArrowPatch((3.3,2.15),(6.7,2.15),arrowstyle='-|>',mutation_scale=14,color=COLORS[0]))
    ax.text(5,2.45,r'$e^0=N\,dt,\quad r>0,\ N>0$',ha='center',fontsize=12)
    ax.text(.9,1.02,r'$n_i=-N^{-1}\partial_t$',ha='center',fontsize=11)
    ax.text(8.9,1.02,r'$n_f=+N^{-1}\partial_t$',ha='center',fontsize=11)
    ax.text(5,.57,r'$S_{\rm GHY}=-[B_{\rm EH}]_i^f,\qquad S_{\rm NY}=\theta[Q]_i^f$',ha='center',fontsize=13)
    ax.text(5,.03,'Zero curvature-square coupling: fixed endpoint r, eta and V; free endpoint lapse.',ha='center',fontsize=10,color='#405064')
    save(fig,output,'fig1_boundary_geometry')
    return sorted(p.name for p in output.glob('*.png'))
