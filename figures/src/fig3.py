import json, csv
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]  # the study repo checkout
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if "Inter" in f: fm.fontManager.addfont(f)
plt.rcParams.update({"font.family":"Inter","font.size":11,"axes.edgecolor":"#bdbdbd","xtick.color":"#666666","ytick.color":"#191919"})
r=json.load(open(ROOT/'partA'/'fc_part_a_report.json')); runs={v['seq']:v for v in r['runs'].values()}
rows=list(csv.DictReader(open(ROOT/'coding'/'codes_A_joined.csv')))
pilot=json.load(open(ROOT/'artifacts_run'/'results.json'))
n={'E0':46,'E3a':46}; cnt={a:{} for a in n}
labels=[('D1','D1 no gradable deliverable'),('D2','D2 explicit ask left unanswered'),('D3','D3 alternative answers where one is asked'),('D4','D4 number or input, neither source nor working shown'),('D5','D5 form, terms or sections not as specified'),('D6','D6 content on an excluded matter')]
def add(a,k): cnt[a][k]=cnt[a].get(k,0)+1
for x in rows:
    a=runs[int(x['seq'])]['arm']
    for c,lab in labels:
        if x[c]=='1': add(a,lab)
for v in runs.values():
    if v['score']==0: add(v['arm'],'Score of zero')
order=['Score of zero']+[l for _,l in labels]
GREY,BLUE,INK,INK2="#9a9a9a","#257de0","#191919","#666666"
fig=plt.figure(figsize=(10,7.4),dpi=200)
ax=fig.add_axes([0.40,0.36,0.57,0.47]); bx=fig.add_axes([0.40,0.10,0.57,0.15])
h=0.36
for i,k in enumerate(order):
    for j,(a,c) in enumerate([('E0',GREY),('E3a',BLUE)]):
        val=cnt[a].get(k,0); y=i+(j-0.5)*h*1.08
        ax.barh(y,val/n[a]*100,height=h,color=c,label=('E0 (baseline)' if a=='E0' else 'E3a (submitted)') if i==0 else None)
        ax.text(val/n[a]*100+0.8,y,f"{val}",va="center",fontsize=9.5,color=INK2)
ax.set_yticks(range(len(order))); ax.set_yticklabels(order,fontsize=10.5); ax.invert_yaxis()
ax.set_xlim(0,90); ax.set_xticks([0,20,40,60,80]); ax.set_xticklabels(["0%","20%","40%","60%","80%"])
ax.set_xlabel("Share of the 46 holdout runs per arm (count at bar end)",color=INK,fontsize=10)
ax.grid(axis="x",color="#ececec",lw=0.8); ax.set_axisbelow(True)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y",length=0); ax.legend(loc="lower right",frameon=False,fontsize=10)
ax.set_title("23 holdout tasks: blind defect codes and zero scores",loc="left",fontsize=11.5,color=INK,x=-0.68)
P=[t for t in pilot['tasks']]; names={'wind-diaphragm-shear':'wind','footing-settlement-verification':'footing','lv-cable-sizing':'lv-cable','permission-to-operate-memo':'permit','heat-rejection-life-cycle-cost':'heat','fire-solve-convergence':'fire'}
xs=range(len(P))
bx.bar(xs,[t['score'] for t in P],width=0.55,color=BLUE)
for i,t in enumerate(P): bx.text(i,t['score']+0.02,f"{t['score']:.3f}",ha="center",fontsize=9,color=INK2)
bx.set_xticks(list(xs)); bx.set_xticklabels([names[t['id']] for t in P],fontsize=10); bx.set_ylim(0,0.5); bx.set_yticks([0,0.25,0.5]); bx.set_yticklabels(["0","0.25","0.5"],fontsize=9)
for s in ("top","right"): bx.spines[s].set_visible(False)
bx.set_title("6 pilot tasks: submitted E3a artifact run, score (all delivered; D1–D6 not coded)",loc="left",fontsize=11.5,color=INK,x=-0.68)
fig.text(0.01,0.975,"E3a runs left more asks unanswered and departed from the specified form more often",fontsize=14,color=INK,ha="left",va="top",weight="semibold")
fig.text(0.01,0.935,"All 29 dev tasks. A run can carry several codes; D5 was also coded undecided in 3 E0 and 2 E3a runs.",fontsize=9.8,color=INK2,ha="left",va="top")
fig.text(0.01,0.012,"Coded blind to arm by fresh Claude agents (one packet exposed an arm cue); Codex second-coded 23 packets, kappa 0.22–0.50;\ndisagreements adjudicated blind. Pilot scores are single E3a runs from Dec 6, outside the trial.",fontsize=8.3,color=INK2)
fig.savefig(ROOT/"figures"/"fig3_failure_breakdown.png"); print(cnt)
