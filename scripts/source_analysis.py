from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
OUT=ROOT/"outputs/tables"; OUT.mkdir(parents=True,exist_ok=True)
def main():
    df=pd.read_csv(INPUT,low_memory=False)
    df["Source title (raw)"]=df["Source title"].fillna("").astype(str).str.replace(r"\\s+"," ",regex=True).str.strip()
    df["Source title (normalised)"]=df["Source title (raw)"].str.casefold()
    source=(df.groupby("Source title (normalised)").agg(
        Documents=("EID","nunique"),
        Citations=("Cited by",lambda x:pd.to_numeric(x,errors="coerce").fillna(0).sum()),
        Display_title=("Source title (raw)","first")).reset_index().sort_values(["Documents","Citations"],ascending=False))
    source.to_csv(OUT/"source_productivity_conservative.csv",index=False)
    variants=df.groupby("Source title (normalised)")["Source title (raw)"].agg(
        lambda x:" | ".join(sorted(set(y for y in x if y)))).reset_index(name="Raw_variants")
    variants.to_csv(OUT/"source_title_harmonisation_review.csv",index=False)
    print("Review source-title variants before definitive source or Bradford analysis.")
if __name__=="__main__": main()
