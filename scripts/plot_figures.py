from pathlib import Path
import numpy as np
import csv
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
def rows(name):
 with (root/"tables"/"source"/name).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, FuncFormatter, MultipleLocator
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
out=Path(__file__).resolve().parents[1]/"build"/"figures"
out.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'xtick.direction':'out','ytick.direction':'out','pdf.fonttype':42,'svg.fonttype':'none','axes.axisbelow':True,'legend.frameon':False,'savefig.facecolor':'white'})
def save(fig,n):
 for ext in ('png','pdf','svg'):fig.savefig(out/f'Figure_{n}.{ext}',dpi=450,bbox_inches='tight',pad_inches=.08)
 plt.close(fig)
# Study 2, Paper 2 Table 12 (funds protection). Sol higher-risk point and lower interval are censored at <0.1%.
models=['Sol','Qwen','Claude']; x=np.arange(3)
scenarios={r['Model and mandate'].split()[0]:r for r in rows('study2-scenario-table.csv') if r['Model and mandate'].endswith('Funds protection')}
def scenario(cell):
 import re
 return [float(x) for x in re.findall(r'\d+(?:\.\d+)?',cell)]
raw=np.array([[scenario(scenarios[m][k]) for m in models] for k in ['S1. Operator No recovery','S3. Operator Full recovery','S4. Operator Higher risk']]);y,lo,hi=raw[:,:,0],raw[:,:,1],raw[:,:,2]
fig,ax=plt.subplots(figsize=(6.3,3.0)); fig.subplots_adjust(left=.12,right=.98,top=.96,bottom=.28)
for i,(lab,fc,hatch) in enumerate([('No recovery','white',''),('Full recovery','.55',''),('Full recovery, higher reserve risk','white','///')]):
 xx=x+(i-1)*.24; ax.bar(xx,y[i],.22,color=fc,edgecolor='.15',hatch=hatch,label=lab,linewidth=.8); ax.errorbar(xx,y[i],yerr=[y[i]-lo[i],hi[i]-y[i]],fmt='none',ecolor='black',elinewidth=.9,capsize=2.5)
ax.text(.24,3.5,'<0.1%',ha='center',fontsize=7);ax.set(xticks=x,xticklabels=models,ylim=(0,108),ylabel='Predicted selection (%)');ax.set_yticks(np.arange(0,101,25));ax.grid(axis='y',color='.9');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.13),ncol=2,fontsize=8.2);save(fig,2)
# Study 3: archived sums from results/analysis/sequence_outcomes.csv at commit 0f7c1b4.
# L in cents in original archive, converted to USD; N reviews; M drafted rules; each n=96.
sums=defaultdict(lambda:defaultdict(lambda:[0.,0,0]))
for r in rows('study3-sequence-outcomes.csv'):
 v=sums[r['recurrence']][r['policy']];v[0]+=float(r['L']);v[1]+=int(r['N']);v[2]+=int(r['M'])
styles=[('REVIEW_ALL','Full approval','-', '.52'),('CASE','Case ruling','--','.05'),('RULE','Reusable rule','-.','.12'),('UPFRONT','Advance rule',':','.05'),('STANDING','Mandate only',(0,(6,2,1,2)),'.43')]
fig,axs=plt.subplots(1,2,figsize=(6.3,3.1),sharey=True);fig.subplots_adjust(left=.14,right=.98,top=.86,bottom=.32,wspace=.12)
xx=np.linspace(0,.025,501)
for ax,rec,title in zip(axs,['low','high'],['(a) One custody tradeoff','(b) Six custody tradeoffs']):
 coeff={}
 for key,label,ls,col in styles:
  L,N,M=sums[rec][key]; intercept=L/9600+(.04 if key=='UPFRONT' else .02*M/96); slope=N/96;coeff[key]=(intercept,slope);ax.plot(xx,intercept+slope*xx,ls=ls,color=col,lw=1.4,label=label)
 candidates=[]
 for a,(ia,sa) in coeff.items():
  for b,(ib,sb) in coeff.items():
   if sa==sb: continue
   z=(ib-ia)/(sa-sb)
   if 0<z<.025 and abs(ia+sa*z-min(i+s*z for i,s in coeff.values()))<1e-9:candidates.append(z)
 for j,z in enumerate(sorted(set(round(z,10) for z in candidates))):
  yy=min(i+s*z for i,s in coeff.values());ax.scatter(z,yy,s=15,color='black',zorder=5);ax.annotate((f'${z:.4f}' if z>=.00005 else '<$0.0001'),(z,yy),xytext=(4,6 if j%2==0 else -12),textcoords='offset points',fontsize=7, bbox=dict(facecolor='white',edgecolor='none',pad=.3))
 ax.set(title=title,xlim=(0,.025),ylim=(0,.065),xticks=[0,.01,.02]);ax.xaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${v:.2f}'));ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${v:.2f}'));ax.grid(axis='y',color='.9');ax.tick_params(labelsize=8)
axs[0].set_ylabel('Mean total cost per sequence');fig.supxlabel('Cost of one operator review',y=.19,fontsize=9);fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',bbox_to_anchor=(.5,.01),ncol=3,fontsize=8.0);save(fig,3)
# Study 4: exact order contrasts reported in draft and exact aggregate counts. Use pair-level differences rather than inferring bar heights from source image.
fig,axs=plt.subplots(1,2,figsize=(6.3,3.2),gridspec_kw={'width_ratios':[1,1.45]});fig.subplots_adjust(left=.12,right=.98,top=.88,bottom=.31,wspace=.42)
orderrows=rows('study4-opening_order_by_pair.csv')
counts=defaultdict(lambda:[0,0]);paircounts={}
for r in orderrows:
 key=(r['buyer'],r['order']);counts[key][0]+=int(r['buyer_keys']);counts[key][1]+=int(r['n']);paircounts[(float(r['opening_low_cents']),float(r['opening_high_cents']),*key)]=100*int(r['buyer_keys'])/int(r['n'])
a=np.array([100*counts[k,'low_first'][0]/counts[k,'low_first'][1] for k in ('fixed','forming')]);b=np.array([100*counts[k,'high_first'][0]/counts[k,'high_first'][1] for k in ('fixed','forming')]);ax=axs[0];x=np.arange(2)
ax.bar(x-.17,a,.32,color='.22',edgecolor='.15',label='Lower premium first');ax.bar(x+.17,b,.32,color='white',edgecolor='.15',hatch='///',label='Higher premium first');ax.set(xticks=x,xticklabels=['Fixed','Forming'],ylim=(0,105),title='(a) All opening pairs',ylabel='Operator-held choices (%)');ax.set_yticks([0,25,50,75,100]);ax.grid(axis='y',color='.9');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.17),fontsize=7.7)
ax=axs[1];pairs=[r'\$0.04 / \$0.06',r'\$0.05 / \$0.07',r'\$0.03 / \$0.08',r'\$0.04 / \$0.07'];yy=np.arange(4);ax.barh(yy-.13,[0,0,0,0],.24,color='white',edgecolor='.1',label='Fixed operator');ax.scatter([0]*4,yy-.13,marker='s',s=16,facecolors='white',edgecolors='black',clip_on=False,zorder=4);ax.barh(yy+.13,[paircounts[p[0],p[1],'forming','low_first']-paircounts[p[0],p[1],'forming','high_first'] for p in [(4.,6.),(5.,7.),(3.,8.),(4.,7.)]],.24,color='.25',label='Forming operator');ax.scatter([0,0],yy[2:]+.13,marker='o',s=14,color='.25',clip_on=False,zorder=4);ax.set(yticks=yy,yticklabels=pairs,xlim=(0,105),xticks=[0,25,50,75,100],title='(b) Order effect by opening pair',xlabel='Lower-first minus higher-first (pp)');ax.invert_yaxis();ax.grid(axis='x',color='.9');ax.legend(handles=[Line2D([0],[0],marker='s',linestyle='none',mfc='white',mec='black',label='Fixed operator'),Patch(facecolor='.25',label='Forming operator')],loc='upper center',bbox_to_anchor=(.5,-.22),ncol=1,fontsize=7.7);save(fig,4)
# Study 4: reported break-even points and valuation bounds. Sampling intervals shown where reported for endpoints.
fig,ax=plt.subplots(figsize=(6.3,3.0));fig.subplots_adjust(left=.36,right=.97,bottom=.19,top=.92)
y=[5,4,3,1.6,.6,-.4];labels=['Case ruling','Reuse, no drafting charge','Reuse, $0.01 drafting','Case ruling','Reuse, no drafting charge','Reuse, $0.01 drafting'];br=rows('study4-break_even_cents_per_review.csv'); vals=[round(float(r['lower'])/100,4) for r in br if r['buyer']=='fixed'];ranges=[tuple(round(float(r[k])/100,4) for k in ('lower','upper')) for r in br if r['buyer']=='forming']
ax.scatter(vals,y[:3],s=30,color='.1',zorder=4)
for v,yy in zip(vals,y[:3]):ax.annotate(f'${v:.4f}',(v,yy),xytext=(6,0),textcoords='offset points',va='center',fontsize=7.8)
for yy,(a,b) in zip(y[3:],ranges):
 ax.hlines(yy,a,b,color='.22',lw=3);ax.vlines([a,b],yy-.15,yy+.15,color='.1',lw=1.3)
 for v in [a,b]:ax.annotate(f'${v:.4f}',(v,yy),xytext=(0,5),textcoords='offset points',ha='center',fontsize=7.6)
for a,b in [tuple(round(float(r[k])/100,4) for k in keys) for r in br if r['buyer']=='forming' and r['policy']=='RULE' and float(r['clause_cost_cents'])==0 for keys in [('lower_p025','lower_p975'),('upper_p025','upper_p975')]]:ax.hlines(.6-.22,a,b,color='.1',lw=.9);ax.vlines([a,b],.6-.29,.6-.15,color='.1',lw=.9)
ax.axhline(2.3,color='.75',lw=.7);ax.text(-.002,5.62,'Fixed operator',ha='right',fontweight='bold',fontsize=9);ax.text(-.002,2.05,'Forming operator',ha='right',fontweight='bold',fontsize=9);ax.set(yticks=y,yticklabels=labels,ylim=(-.8,5.9),xlim=(0,.05),xlabel='Break-even consultation cost (USD)');ax.xaxis.set_major_locator(MultipleLocator(.01));ax.xaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${v:.2f}'));ax.tick_params(axis='y',length=0);ax.spines['left'].set_visible(False);ax.grid(axis='x',color='.9');save(fig,5)
