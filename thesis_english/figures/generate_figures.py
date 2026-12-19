from pathlib import Path
import re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
root=Path(__file__).resolve().parent.parent
figdir=root/'figures'
ff=Path('/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf')
if ff.exists():
 font_manager.fontManager.addfont(str(ff))
 family=font_manager.FontProperties(fname=str(ff)).get_name()
else:family='serif'
plt.rcParams.update({'font.family':family,'font.size':9.2,'axes.titlesize':9.3,'axes.labelsize':9.2,'xtick.labelsize':8.8,'ytick.labelsize':8.5,'legend.fontsize':8.3,'axes.linewidth':0.65,'figure.facecolor':'white','savefig.facecolor':'white','pdf.fonttype':42})
# The 2023 published cluster populations (reproduce Figure 5.2).
sizes=np.array([400,300,2500,700,500,800]); labs=[f'C{i}' for i in range(1,7)]
fig,ax=plt.subplots(figsize=(4.9,2.10));xx=np.arange(6)
bars=ax.bar(xx,sizes,color=['.25','.46','.62','.73','.82','.56'],width=.65,
            edgecolor='black',linewidth=.55)
for b,val in zip(bars,sizes):
 ax.text(b.get_x()+b.get_width()/2,b.get_height()+48,f'{val:,}',ha='center',fontsize=8.5)
ax.set_xticks(xx,labs);ax.set_ylim(0,2790);ax.set_ylabel('Number of branches')
ax.grid(axis='y',color='.86',linewidth=.5);ax.spines[['top','right']].set_visible(False)
ax.set_axisbelow(True)
fig.subplots_adjust(left=.16,right=.98,bottom=.18,top=.92)
fig.savefig(figdir/'cluster_sizes.png',dpi=250);plt.close(fig)
# Published dispersion family matrix; no recomputations or changes
matrix=np.array([[15,14,23,19,29,29],[10,10,16,13,20,15],[10,13,24,13,20,11],[10,20,16,13,21,13],[11,12,18,17,30,13],[10,14,16,13,20,15],[10,10,16,13,20,25]])
names=['Business potential','Credit','Financial health','Investment','Size','Transaction value','Transaction volume']
fig,ax=plt.subplots(figsize=(4.85,3.05))
ax.imshow(matrix,cmap='Greys',vmin=8,vmax=33,aspect='auto')
ax.set_xticks(range(6),[f'C{i}' for i in range(1,7)])
ax.set_yticks(range(7),names)
for i in range(7):
 for j in range(6):
  ax.text(j,i,f'{matrix[i,j]}%',ha='center',va='center',fontsize=8.6,color='white' if matrix[i,j]>=23 else 'black',fontweight='medium')
ax.set_xticks(np.arange(-.5,6,1),minor=True);ax.set_yticks(np.arange(-.5,7,1),minor=True)
ax.grid(which='minor',color='white',linewidth=1);ax.tick_params(which='minor',bottom=False,left=False)
for sp in ax.spines.values():sp.set_visible(False)
fig.subplots_adjust(left=.31,right=.99,bottom=.13,top=.99)
fig.savefig(figdir/'dispersion_heatmap.png',dpi=250);fig.savefig(figdir/'dispersion_heatmap.pdf');plt.close(fig)
# Same results as audit table, plot panels stacked to retain 8pt labels at final book width
log=(root/'audit/audit_results.txt').read_text()
rows=[]
for line in log.splitlines():
 if re.match(r'^\s*\d{1,2}\s+\d\.\d{3}',line):
  v=line.split()
  if len(v)==7:rows.append([int(v[0])]+[float(x) for x in v[1:]])
assert len(rows)==10
arr=np.array(rows);k=arr[:,0]
fig,axs=plt.subplots(2,1,figsize=(4.88,4.65),sharex=True)
a=axs[0];a.plot(k,arr[:,1],color='black',lw=1.2,marker='o',ms=3.8,label='Adjusted Rand index')
a.plot(k[1:],arr[1:,2],color='.45',lw=1.25,marker='s',ms=3.7,label='Silhouette')
a.set_ylim(0,1.06);a.set_ylabel('Index value');a.legend(loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False,ncol=2,fontsize=8.3,handlelength=1.4)
a=axs[1];a.plot(k,arr[:,4],color='black',lw=1.2,marker='o',ms=3.8,label='Simple mean')
a.plot(k,arr[:,5],color='.45',lw=1.25,marker='s',ms=3.7,label='Branch-weighted mean')
a.axhline(20,color='.3',ls='--',lw=.85,label='20% cutoff');a.set_ylim(12,35)
a.set_ylabel('Relative dispersion (%)');a.set_xlabel('Number of groups ($K$)')
a.legend(loc='upper right',frameon=False,fontsize=8.1,ncol=2,handlelength=1.4)
for a in axs:
 a.set_xlim(1,10);a.spines[['top','right']].set_visible(False);a.grid(axis='y',lw=.5,color='.88');a.set_xticks(range(1,11))
fig.subplots_adjust(left=.14,right=.98,bottom=.105,top=.90,hspace=.22)
fig.savefig(figdir/'audit_k_comparison.pdf');fig.savefig(figdir/'audit_k_comparison.png',dpi=240);plt.close(fig)
print('Source-backed cluster sizes, dispersion heatmap and K comparison regenerated.')
