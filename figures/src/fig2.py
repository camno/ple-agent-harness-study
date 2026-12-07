import json, statistics as st
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]  # the study repo checkout
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if "Inter" in f: fm.fontManager.addfont(f)
plt.rcParams.update({"font.family":"Inter","font.size":11,"axes.edgecolor":"#bdbdbd","axes.labelcolor":"#191919","xtick.color":"#666666","ytick.color":"#666666"})
r=json.load(open(ROOT/'partA'/'fc_part_a_report.json'))
runs=r['runs']; b=r['cost_holdout']['base']
tasks=sorted(b['task_means_new'])
sc=lambda t,a: st.mean(runs[f"{t}|{p}|{a}"]['score'] for p in (1,2))
E0={t:(b['task_means_old'][t],sc(t,'E0')) for t in tasks}
E3={t:(b['task_means_new'][t],sc(t,'E3a')) for t in tasks}
GREY,BLUE,INK,INK2="#9a9a9a","#257de0","#191919","#666666"
fig,ax=plt.subplots(figsize=(10,6.2),dpi=200)
for t in tasks:
    ax.plot([E0[t][0],E3[t][0]],[E0[t][1],E3[t][1]],color="#d9d9d9",lw=1,zorder=1)
ax.scatter([v[0] for v in E0.values()],[v[1] for v in E0.values()],s=46,color=GREY,edgecolor="white",lw=1.5,zorder=2,label="E0 (baseline: minimal + MCP)")
ax.scatter([v[0] for v in E3.values()],[v[1] for v in E3.values()],s=46,color=BLUE,edgecolor="white",lw=1.5,zorder=3,label="E3a (submitted)")
m0=(b['equal_task_mean_old'],st.mean(v[1] for v in E0.values())); m3=(b['equal_task_mean_new'],st.mean(v[1] for v in E3.values()))
ax.scatter(*m0,s=220,marker="D",color=GREY,edgecolor=INK,lw=1.2,zorder=4)
ax.scatter(*m3,s=220,marker="D",color=BLUE,edgecolor=INK,lw=1.2,zorder=5)
ax.annotate(f"E0 mean\n${m0[0]:.2f}, {m0[1]:.3f}",m0,xytext=(m0[0]*1.35,m0[1]+0.11),fontsize=10,color=INK,arrowprops=dict(arrowstyle="-",color=INK2,lw=0.8))
ax.annotate(f"E3a mean\n${m3[0]:.2f}, {m3[1]:.3f}",m3,xytext=(1.3,0.05),fontsize=10,color=INK,arrowprops=dict(arrowstyle="-",color=INK2,lw=0.8))
t="data-center-site-model"
ax.annotate("data-center-site-model:\nE0 1.0 on both pairs, E3a 0.0",E3[t],xytext=(E3[t][0]*1.6,0.5),fontsize=9.5,color=INK2,arrowprops=dict(arrowstyle="-",color=INK2,lw=0.8))
ax.axvline(4.0,color="#bdbdbd",ls=(0,(4,3)),lw=1,zorder=0); ax.text(4.1,0.98,"SAP ceiling for E3a: $4.00\nmean cost per run on each task",fontsize=9.5,color=INK2,va="top")
ax.set_xscale("log"); ax.set_xticks([0.25,0.5,1,2,4,8,16]); ax.set_xticklabels(["$0.25","$0.50","$1","$2","$4","$8","$16"])
ax.set_xlim(0.2,18); ax.set_ylim(-0.05,1.05)
ax.set_xlabel("Mean model cost per run (metered, log scale)"); ax.set_ylabel("Mean task score (2 runs)")
ax.grid(axis="y",color="#ececec",lw=0.8); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper left",frameon=False,fontsize=10)
fig.text(0.01,0.975,"E3a costs about the same as E0 on the holdout and scores 0.038 lower",fontsize=14,color=INK,ha="left",va="top",weight="semibold")
fig.text(0.01,0.925,"23 holdout dev tasks, 2 runs per task and arm, Gemini 3.8 Flash; lines join each task's two arms; diamonds are equal-task means",fontsize=10,color=INK2,ha="left",va="top")
fig.text(0.01,0.01,"Source: FC Part A report (fc 1.21). Cost = FC metered estimate: token counts at Flash list price (E3a: the larger of that and its own ledger); judge not included",fontsize=8.5,color=INK2)
fig.subplots_adjust(top=0.86,bottom=0.12,left=0.08,right=0.98)
fig.savefig(ROOT/"figures"/"fig2_score_vs_cost.png"); print(m0,m3)
