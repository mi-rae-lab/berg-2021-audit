"""Generate deterministic, self-contained SVGs from the checked CSVs."""
from audit import read,Q,compare
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import f
from pathlib import Path
from matplotlib.ticker import PercentFormatter
plt.rcParams.update({'svg.hashsalt':'Berg2021','font.family':'DejaVu Sans','font.size':11,'text.color':'#152e45','axes.labelcolor':'#31495b','axes.edgecolor':'#cbd8de','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'xtick.color':'#425c70','ytick.color':'#273e52','xtick.major.size':0,'ytick.major.size':0,'axes.titleweight':'bold','axes.titlelocation':'left','axes.titlepad':17,'axes.axisbelow':True})
PATH=Path(__file__).resolve().parents[1]/'figures'
navy,teal,red,gold='#143652','#007a76','#be451e','#966500'
colors=[navy,teal,red,'#7256a3']
def header(fig,a,b,foot):
    fig.text(.045,.92,a,fontsize=20,weight='bold')
    fig.text(.045,.87,b,fontsize=11.5,color='#435f74')
    fig.text(.045,.048,foot,fontsize=10,color='#466075')
def save(fig,key):
    fig.savefig(PATH/(key+'.svg'),format='svg',metadata={'Date':None,'Creator':'Berg 2021 audit'},facecolor='white')
    plt.close(fig)
def main():
    A=read('data/source_A.csv');B=read('data/source_B.csv');compare(A,B)
    rows=read('results/compatibility.csv')
    get=lambda d:[r for r in rows if r['mode']=='nearest' and r['d']==str(d)]
    names=['CNC words','CNC quality','Quiet sentences','Quiet quality','Noise sentences','Noise quality','Vowels']
    y=np.arange(7)[::-1]
    fig=plt.figure(figsize=(12,6.6))
    header(fig,'Which degrees of freedom fit the effect sizes?','Seven tests in Table II and Section III   /   Error degrees of freedom held at 35','Bands use rounding of both F and partial η². A matching value cannot identify which hypothesis the authors tested.')
    a=fig.add_axes([.19,.20,.33,.53]);b=fig.add_axes([.62,.20,.315,.53])
    a.set_title('Partial η²');b.set_title('Compatible numerator df')
    for ax in [a,b]:
        ax.grid(axis='x',color='#e3eaef')
        ax.set_ylim(-.65,6.65)
        ax.set_yticks(y,names if ax==a else [])
    a.set_xlim(.20,.69)
    a.set_xticks([.2,.3,.4,.5,.6])
    lo=[float(Q(r['d_lo'])) for r in get(3)];hi=[float(Q(r['d_hi'])) for r in get(3)]
    a.hlines(y,[float(r['eta_center']) for r in get(3)],[float(r['eta']) for r in get(3)],color='#bfcdd4',lw=2)
    for d,key,c,mark,lab in [(3,'eta_center',red,'o','df 3'),(4,'eta_center',teal,'o','df 4'),(3,'eta',navy,'s','Printed')]:
        a.scatter([float(r[key]) for r in get(d)],y,s=47 if lab!='Printed' else 133,edgecolors=c,facecolors=c if lab!='Printed' else 'none',marker=mark,lw=1.25,label=lab,zorder=4)
    a.legend(ncol=3,loc='lower center',bbox_to_anchor=(.45,-.27),frameon=False,handletextpad=.12,columnspacing=1.3)
    b.axvspan(max(lo),min(hi),color='#b4e8d8')
    b.axvline(4,color=navy,lw=1.3)
    b.hlines(y,lo,hi,color=teal,lw=3)
    for c in [lo,hi]:b.scatter(c,y,marker='|',s=108,color=teal)
    b.set_xticks([3.9,4,4.1,4.2])
    b.set_xlim(3.81,4.22)
    b.text(.5,-.21,'Shared interval   3.99954 – 4.01497',transform=b.transAxes,ha='center',weight='bold',color=teal)
    save(fig,'effect')
    fig=plt.figure(figsize=(12,6.5))
    header(fig,'Recognition means rose beyond eight channels','Printed group means and listener counts   /   Acute HDCIS programs   /   Ten listeners','Lines connect tested settings only. Counts use the paper’s ≥10% criterion. No paired confidence intervals were reported.')
    a=fig.add_axes([.092,.19,.44,.55]);b=fig.add_axes([.67,.19,.26,.55])
    a.set_title('Mean correct (%)');b.set_title('Improved from 8 to 12')
    a.grid(axis='y',color='#e3eaef')
    a.set_ylim(0,100);a.set_xlim(3.7,14.4)
    a.set_xticks([4,8,10,12]);a.set_xlabel('Nominal channels',labelpad=10)
    b.set_xticks([0,2,4,6,8,10]);b.set_xlim(0,10)
    b.grid(axis='x',color='#e3eaef');b.set_xlabel('Listeners',labelpad=10)
    b.set_yticks([3,2,1,0],['Quiet','CNC','Vowels','Noise'])
    for j,(idx,label,c) in enumerate([(2,'Quiet',teal),(0,'CNC',navy),(6,'Vowels',colors[3]),(4,'Noise',red)]):
        row=B[idx]; vals=[int(row['m'+str(k)]) for k in [4,8,10,12]]
        a.plot([4,8,10,12],vals,marker=['o','s','^','D'][j],color=c,ms=7,lw=2.5)
        a.text(12.25,vals[-1],label,va='center',color=c,weight='bold')
        count,=[int(r['value']) for r in A if r['kind']=='clinical' and r['column']=='improved count' and r['outcome']==row['outcome']]
        b.barh(3-j,10,color='#edf2f4',height=.42)
        b.barh(3-j,count,color=c,height=.42)
        b.text(count+.28,3-j,str(count),color=c,weight='bold',va='center',fontsize=13)
    save(fig,'recognition')
    fig=plt.figure(figsize=(12,6.15))
    header(fig,'Vowel recognition depends on the test definition','Right-tail probabilities under two reference laws   /   The shaded F bin is 4.065 to 4.075','The printed p of .008 represents .0075 to .0085 under nearest rounding. The df 4 calculation is a sensitivity test.')
    for i,limits in enumerate([(2.5,6),(4.060,4.080)]):
        a=fig.add_axes([.102+.475*i,.205,.368,.525])
        a.set_title(['F reference curves','Rounding detail'][i])
        a.set_xlim(*limits);a.set_ylim(*[(0,.08),(.006,.016)][i])
        a.grid(color='#edf2f4')
        a.axvspan(4.065,4.075,color='#dfe9ef')
        a.axhspan(.0075,.0085,color='#abe4d4')
        a.axvline(4.07,c=navy,ls=':',lw=1)
        if i:a.set_xticks([4.06,4.065,4.07,4.075,4.08])
        for d,c in [(3,red),(4,teal)]:
            t=np.linspace(*limits,250)
            a.plot(t,f.sf(t,d,35),lw=2.4,color=c,label='F('+str(d)+', 35)')
            a.scatter(4.07,f.sf(4.07,d,35),s=42,color=c)
        if i:
            for u,s,c in [(.01465,'df 3    p ≈ .01398',red),(.00896,'df 4    p ≈ .00820',teal)]:a.text(4.07,u,s,color=c,ha='center',weight='bold')
        else:a.legend(frameon=False)
        a.set_xlabel('F statistic',labelpad=8)
        if not i:a.set_ylabel('Upper-tail p',labelpad=6)
    save(fig,'vowel')
    fig=plt.figure(figsize=(12,5.7))
    header(fig,'Where did each study actually test?','Design comparison   /   Each point is a nominal setting, without an assumed equivalence across devices.','* Clarion maxima were 7 or 8. The nominal 12 program in Berg retained clinical exclusions for five listeners.')
    a=fig.add_axes([.35,.225,.60,.515])
    a.set_xlim(.3,20.5);a.set_ylim(-.5,4.5)
    a.grid(axis='x',color='#e3eaef')
    a.axvspan(7.7,8.3,color='#dfefe9')
    rows=read('data/settings.csv')
    a.set_yticks(range(4,-1,-1),[r['arm'] for r in rows])
    a.set_xticks([1,2,3,4,6,7,8,10,12,16,20])
    a.set_xlabel('Nominal count',labelpad=10)
    for i,r in enumerate(rows):
        xs=list(map(int,r['setting'].split()))
        a.scatter(xs,[4-i]*len(xs),s=80,marker='s' if i<2 else 'o',color=[navy,navy,red,red,teal][i])
    save(fig,'settings')
if __name__=='__main__':main()
