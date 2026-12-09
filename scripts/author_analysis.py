from pathlib import Path
import pandas as pd, itertools, json, networkx as nx
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
TABLES = ROOT / "outputs/tables"
NETWORKS = ROOT / "outputs/networks"
TABLES.mkdir(parents=True, exist_ok=True)
NETWORKS.mkdir(parents=True, exist_ok=True)

def split_semicolon(value):
    return [] if pd.isna(value) else [part.strip() for part in str(value).split(";") if part.strip()]

def main():
    df = pd.read_csv(INPUT, low_memory=False)
    author_rows, mismatch_rows, edge_counts = [], [], Counter()
    for _, row in df.iterrows():
        names = split_semicolon(row.get("Author full names"))
        ids = split_semicolon(row.get("Author(s) ID"))
        if len(names) != len(ids):
            mismatch_rows.append({
                "EID": row["EID"], "Author_names_count": len(names),
                "Author_IDs_count": len(ids), "Author_names_raw": row.get("Author full names"),
                "Author_IDs_raw": row.get("Author(s) ID")
            })
            continue
        ids_in_document = []
        for name, author_id in zip(names, ids):
            if author_id.lower() not in {"nan", "none"}:
                author_rows.append({"Author_ID": author_id, "Author_name": name, "EID": row["EID"]})
                ids_in_document.append(author_id)
        edge_counts.update(itertools.combinations(sorted(set(ids_in_document)), 2))

    authors = pd.DataFrame(author_rows, columns=["Author_ID", "Author_name", "EID"])
    authors = authors.drop_duplicates(["Author_ID", "EID"])
    productivity = authors.groupby("Author_ID").agg(
        Documents=("EID", "nunique"),
        Name_forms=("Author_name", lambda values: " | ".join(sorted(set(values.astype(str)))))
    ).reset_index().sort_values("Documents", ascending=False)
    productivity.to_csv(TABLES / "author_productivity_by_scopus_id.csv", index=False)

    edges = pd.DataFrame([
        {"Author_ID_1": left, "Author_ID_2": right, "Joint_documents": count}
        for (left, right), count in edge_counts.items()
    ], columns=["Author_ID_1", "Author_ID_2", "Joint_documents"])
    edges.to_csv(TABLES / "author_coauthorship_edges.csv", index=False)
    pd.DataFrame(mismatch_rows, columns=[
        "EID", "Author_names_count", "Author_IDs_count", "Author_names_raw", "Author_IDs_raw"
    ]).to_csv(TABLES / "author_name_id_mismatch_review.csv", index=False)

    graph = nx.Graph()
    for _, item in productivity.iterrows():
        graph.add_node(item.Author_ID, documents=int(item.Documents))
    for _, item in edges.iterrows():
        graph.add_edge(item.Author_ID_1, item.Author_ID_2, weight=int(item.Joint_documents))
    metrics = {
        "nodes": graph.number_of_nodes(), "edges": graph.number_of_edges(),
        "components": nx.number_connected_components(graph),
        "largest_component": max(map(len, nx.connected_components(graph)), default=0),
        "isolates": len(list(nx.isolates(graph))),
        "name_id_mismatch_records_excluded": len(mismatch_rows)
    }
    (NETWORKS / "author_network_metrics.json").write_text(json.dumps(metrics, indent=2))
    nx.write_graphml(graph, NETWORKS / "author_coauthorship.graphml")
    print(f"Author analysis complete. {len(mismatch_rows)} records with name/ID count mismatches were excluded and exported for manual review.")

if __name__ == "__main__":
    main()
