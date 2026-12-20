"""Generate the portfolio architecture diagram (PNG) using Matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(16, 11.5), dpi=180)
fig.patch.set_facecolor("#F7FAFC")
ax.set(xlim=(0, 1600), ylim=(1150, 0)); ax.axis("off")
C = {"ink":"#183447", "muted":"#537183", "line":"#7895A3",
     "source":"#EAF1F5","etl":"#E3F1F6","model":"#E3F2EB","dax":"#FFF1D8","report":"#DFEAF8"}

def text(x,y,s,size=13,color=C["ink"],weight="normal",align="left"):
    ax.text(x,y,s,fontsize=size,color=color,fontweight=weight,ha=align,va="center",linespacing=1.42)

def card(x,y,w,h,title,body,fill):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=12",facecolor=fill,edgecolor="#B7C9D2",linewidth=1.1))
    text(x+16,y+23,title,12.3,weight="bold")
    ax.text(x+16,y+42,body,fontsize=10.3,ha="left",va="top",color=C["ink"],linespacing=1.45)
def arrow(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=12,lw=1.4,color=C["line"]))
def row(y,label,sub):
    text(38,y+18,label,14,weight="bold")
    text(38,y+51,sub,10.1,color=C["muted"])
def line(x1,y1,x2,y2):ax.plot([x1,x2],[y1,y2],color=C["line"],lw=1.35)

text(38,38,"WILAYA DE CASABLANCA",23,weight="bold")
text(38,75,"End-to-end Power BI architecture  |  2024–2025 training dataset",13,color=C["muted"])
text(1562,40,"DOHA BELGHADI",10.5,weight="bold",align="right")
xs=[241,574,907,1240]; w=310
row(111,"EXCEL SOURCES","15 workbooks\n4 source domains")
source=[("Mail register","7,231 raw rows\nOne workbook"),("Citizen complaints","5,662 records\n12 monthly workbooks"),("Development projects","120 projects · 8 quarters\nOne workbook"),("Reference data","Services · prefectures\nCategories · sectors")]
for x,(title,body) in zip(xs,source):card(x,111,w,102,title,body,C["source"])
row(251,"POWER QUERY","Extract, transform\nand load")
etl=[("Clean & normalize","Remove 45 duplicate rows\nFrench-locale date parsing\n30 service aliases → 10 keys\nCalculate nullable delays"),("Consolidate & clean","Combine 12 monthly sheets\nRetain source filename\nTrim / unknown members\nGroup channels; compute delays"),("Separate fact grains","Type dates / MDH values\nKeep one budget per project\nUnpivot 8 quarterly fields\nDrop nulls; preserve zero"),("Prepare dimensions","Promote headers; type text keys\nAdd PA00 and CAT00\nUnknown membership\nPreserve reference categories")]
for x,(title,body) in zip(xs,etl):
    arrow(x+w/2,213,x+w/2,251);card(x,251,w,149,title,body,C["etl"])
row(433,"SEMANTIC\nMODEL","")
model=[("Courriers","7,186 unique letters\nGrain: one letter"),("Reclamations","5,662 unique complaints\nGrain: one complaint"),("Projets + SuiviProjets","120 project snapshots\n773 project-quarter observations"),("Five dimensions","Calendrier (731 dates) +\n4 reference dimensions")]
for x,(title,body) in zip(xs,model):
    arrow(x+w/2,400,x+w/2,438);card(x,438,w,113,title,body,C["model"])
text(38,1084,"Constellation: 10 documented single-direction 1:* relationships. Financial values stay at project grain.",10.5,color=C["muted"])
for x in xs:line(x+w/2,551,x+w/2,605)
line(xs[0]+w/2,605,xs[-1]+w/2,605)
arrow(895,605,895,635)
row(635,"DAX / QUALITY","Context-aware\nmeasures and checks")
card(241,635,789,127,"Mesures · 48 documented DAX measures","24 business indicators: count, average, ratio, quarterly trends · 24 alert, color and subtitle measures\nOriginal query evaluates 24 global KPIs. Project amounts are not duplicated in history.",C["dax"])
card(1052,635,498,127,"Independent source audit (added)","Python reads the original workbooks directly.\n24 / 24 KPI values match · 7 tests passed.\nNot part of the Power BI refresh pipeline.", "#F0F2F4")
arrow(635,762,635,794);line(445,794,1346,794)
row(822,"BI REPORT","Three native\ninteractive pages")
for x,title,body in [(241,"Synthèse","Executive indicators and alert cards\nMail delay trends; pending by service"),(697,"Réclamations","Treatment and response delays\nPrefecture, category, channel, month"),(1153,"Projets","Budget and commitment rate\nQuarterly progress, status, delays")]:
    ww=397
    arrow(x+ww/2,794,x+ww/2,822);card(x,822,ww,104,title,body,C["report"])
ax.plot([38,1562],[961,961],lw=1,color="#B7C9D2")
text(38,994,"Refresh boundary",11.5,weight="bold")
text(38,1024,"Power BI Desktop imports the Excel training files through Power Query; filters evaluate DAX locally.",11,color=C["muted"])
text(38,1054,"Reconstructed source references and independent Python tests are provided separately in the repository.",11,color=C["muted"])
text(1562,1100,"Portfolio project · not an official Wilaya deployment",10,color=C["muted"],align="right")
fig.subplots_adjust(left=.015,right=.985,top=.985,bottom=.015)
fig.savefig(Path(__file__).parent/"images"/"architecture.png",facecolor=fig.get_facecolor(),bbox_inches="tight",pad_inches=.08)
