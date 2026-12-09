from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
OUT=ROOT/"outputs/tables"; OUT.mkdir(parents=True,exist_ok=True)
def main():
    df=pd.read_csv(INPUT,low_memory=False)
    df[["EID","Affiliations"]].fillna("").to_csv(OUT/"affiliations_for_country_harmonisation.csv",index=False)
    print("Affiliations exported for manual country harmonisation; no country inference performed.")
if __name__=="__main__": main()
