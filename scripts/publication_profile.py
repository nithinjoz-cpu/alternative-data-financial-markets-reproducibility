from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
TABLES=ROOT/"outputs/tables"; FIGURES=ROOT/"outputs/figures"
TABLES.mkdir(parents=True,exist_ok=True); FIGURES.mkdir(parents=True,exist_ok=True)

def main():
    df=pd.read_csv(INPUT,low_memory=False)
    df["Year"]=pd.to_numeric(df["Year"],errors="coerce")
    annual=df.groupby("Year").size().rename("Documents").reset_index()
    annual["Share_percent"]=(annual["Documents"]/len(df)*100).round(1)
    annual.to_csv(TABLES/"annual_publication_output.csv",index=False)
    types=df["Document Type"].value_counts(dropna=False).rename_axis("Document_Type").reset_index(name="Documents")
    types["Share_percent"]=(types["Documents"]/len(df)*100).round(1)
    types.to_csv(TABLES/"document_type_summary.csv",index=False)
    cites=pd.to_numeric(df["Cited by"],errors="coerce").fillna(0)
    pd.DataFrame([{"records":len(df),"total_citations":int(cites.sum()),
      "mean_citations":round(cites.mean(),2),"median_citations":cites.median(),
      "sd_citations":round(cites.std(),2),"uncited_records":int((cites==0).sum()),
      "top10_citation_share_percent":round(cites.nlargest(10).sum()/cites.sum()*100,1)}]).to_csv(TABLES/"citation_summary.csv",index=False)
    fig,ax=plt.subplots(figsize=(10.5,5.8))
    bars=ax.bar(annual["Year"].astype(int).astype(str),annual["Documents"],edgecolor="black",linewidth=.6)
    ax.set(title="Annual Publication Output on Alternative Data in Financial Markets",xlabel="Publication year",ylabel="Number of publications")
    ax.grid(axis="y",linestyle="--",alpha=.4); ax.set_axisbelow(True)
    for b,v in zip(bars,annual["Documents"]): ax.annotate(str(v),(b.get_x()+b.get_width()/2,b.get_height()),xytext=(0,4),textcoords="offset points",ha="center",fontsize=9)
    ax.text(.5,-.19,"*2026 is partial-year coverage through 8 December 2026. Fixed corpus: 171 records.",transform=ax.transAxes,ha="center",fontsize=8)
    fig.tight_layout(); fig.savefig(FIGURES/"annual_publication_output.png",dpi=400,bbox_inches="tight"); fig.savefig(FIGURES/"annual_publication_output.pdf",bbox_inches="tight"); plt.close(fig)

if __name__=="__main__": main()
