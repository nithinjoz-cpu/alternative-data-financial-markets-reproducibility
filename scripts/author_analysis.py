from pathlib import Path
import pandas as pd, itertools, json, networkx as nx
from collections import Counter
R=Path(__file__).resolve().parents[1]; I=R/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"; T=R/"outputs/tables"; N=R/"outputs/networks"; T.mkdir(parents=True,exist_ok=True); N.mkdir(parents=True,exist_ok=True)
def split(x): return [] if pd.isna(x) else [z.strip() for z in str(x).split(";") if z.strip()]
def main():
 d=pd.read_csv(I,low_memory=False); rows=[]; edges=Counter(); mismatch_rows=[]
 for _,r in d.iterrows():
  names,ids=split(r.get("Author full names")),split(r.get("Author(s) ID"))
  if len(names)!=len(ids):
   mismatch_rows.append({"EID":r["EID"],"Author_names_count":len(names),"Author_IDs_count":len(ids),"Author_names_raw":r.get("Author full names"),"Author_IDs_raw":r.get("Author(s) ID")})
   continue
  aids=[]
  for name,aid in zip(names,ids):
   if aid.lower() not in {"nan","none"}: rows.append({"Author_ID":aid,"Author_name":name,"EID":r["EID"]}); aids.append(aid)
  edges.update(itertools.combinations(sorted(set(aids)),2))
 a=pd.DataFrame(rows).drop_duplicates(["Author_ID","EID"])
 p=a.groupby("Author_ID").agg(Documents=("EID","nunique"),Name_forms=("Author_name",lambda x:" | ".join(sorted(set(x.astype(str)))))).reset_index().sort_values("Documents",ascending=False)
 p.to_csv(T/"author_productivity_by_scopus_id.csv",index=False)
 e=pd.DataFrame([{"Author_ID_1":x,"Author_ID_2":y,"Joint_documents":n} for (x,y),n in edges.items()]); e.to_csv(T/"author_coauthorship_edges.csv",index=False)
 pd.DataFrame(mismatch_rows,columns=["EID","Author_names_count","Author_IDs_count","Author_names_raw","Author_IDs_raw"]).to_csv(T/"author_name_id_mismatch_review.csv",index=False)
 g=nx.Graph()
 for _,r in p.iterrows(): g.add_node(r.Author_ID,documents=int(r.Documents))
 for _,r in e.iterrows(): g.add_edge(r.Author_ID_1,r.Author_ID_2,weight=int(r.Joint_documents))
 stats={"nodes":g.number_of_nodes(),"edges":g.number_of_edges(),"components":nx.number_connected_components(g),"largest_component":max(map(len,nx.connected_components(g)),default=0),"isolates":len(list(nx.isolates(g))),"name_id_mismatch_records_excluded":len(mismatch_rows)}
 (N/"author_network_metrics.json").write_text(json.dumps(stats,indent=2)); nx.write_graphml(g,N/"author_coauthorship.graphml")
 print(f"Author-ID analysis complete. {len(mismatch_rows)} records with name/ID count mismatches were excluded and exported for review.")
if __name__=="__main__": main()
