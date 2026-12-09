from pathlib import Path
import pandas as pd, itertools, json, networkx as nx
from collections import Counter
R=Path(__file__).resolve().parents[1]; I=R/"data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"; O=R/"outputs/networks"; O.mkdir(parents=True,exist_ok=True)
def main():
 d=pd.read_csv(I,low_memory=False); freq=Counter(); edges=Counter()
 for v in d["Author Keywords (Cleaned)"].dropna():
  ts=sorted(set(x.strip() for x in str(v).split(";") if x.strip())); freq.update(ts); edges.update(itertools.combinations(ts,2))
 keep={t for t,n in freq.items() if n>=3}; g=nx.Graph()
 for t in keep: g.add_node(t,documents=int(freq[t]))
 for (a,b),n in edges.items():
  if a in keep and b in keep: g.add_edge(a,b,weight=int(n))
 nx.write_graphml(g,O/"author_keyword_cooccurrence.graphml")
 x={"minimum_document_frequency":3,"nodes":g.number_of_nodes(),"edges":g.number_of_edges(),"components":nx.number_connected_components(g),"largest_component":max(map(len,nx.connected_components(g)),default=0),"isolates":len(list(nx.isolates(g)))}
 (O/"author_keyword_network_metrics.json").write_text(json.dumps(x,indent=2)); print(json.dumps(x,indent=2))
if __name__=="__main__": main()
