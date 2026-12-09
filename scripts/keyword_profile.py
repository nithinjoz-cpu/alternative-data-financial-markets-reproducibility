from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
OUT=ROOT/"outputs/tables"; OUT.mkdir(parents=True,exist_ok=True)
def count_field(df,column,filename):
    counts={}
    for value in df[column].dropna():
        for term in set(x.strip() for x in str(value).split(";") if x.strip()):
            counts[term]=counts.get(term,0)+1
    pd.DataFrame(sorted(counts.items(),key=lambda x:(-x[1],x[0])),columns=["Keyword","Documents"]).to_csv(OUT/filename,index=False)
def main():
    df=pd.read_csv(INPUT,low_memory=False)
    count_field(df,"Author Keywords (Cleaned)","author_keyword_frequency.csv")
    count_field(df,"Index Keywords (Cleaned)","index_keyword_frequency.csv")
if __name__=="__main__": main()
