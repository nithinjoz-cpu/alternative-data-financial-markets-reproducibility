from pathlib import Path
import pandas as pd, json
ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
OUT=ROOT/"outputs/tables"; OUT.mkdir(parents=True,exist_ok=True)
EXPECTED=171
def main():
    if not INPUT.exists(): raise FileNotFoundError(f"Place authorised Scopus CSV at {INPUT}")
    d=pd.read_csv(INPUT,low_memory=False)
    required=["EID","Year","Document Type","Title","Abstract","Author Keywords","Index Keywords"]
    missing=[c for c in required if c not in d.columns]
    if missing: raise ValueError(f"Missing columns: {missing}")
    s={"rows":len(d),"unique_eids":int(d.EID.nunique()),"blank_eids":int(d.EID.isna().sum()),
       "duplicate_eids":int(d.EID.duplicated().sum()),"year_min":int(pd.to_numeric(d.Year,errors="coerce").min()),
       "year_max":int(pd.to_numeric(d.Year,errors="coerce").max()),"abstracts_present":int(d.Abstract.notna().sum()),
       "doi_present":int(d.DOI.notna().sum()),"document_types":{str(k):int(v) for k,v in d["Document Type"].value_counts().items()}}
    s["fixed_boundary_pass"]=s["rows"]==EXPECTED and s["unique_eids"]==EXPECTED and s["blank_eids"]==0 and s["duplicate_eids"]==0
    (OUT/"corpus_validation.json").write_text(json.dumps(s,indent=2))
    print(json.dumps(s,indent=2))
    if not s["fixed_boundary_pass"]: raise SystemExit("STOP: fixed 171-record boundary failed")
if __name__=="__main__": main()
