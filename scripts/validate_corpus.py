"""Validate the fixed 171-record Scopus corpus before analysis."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv"
OUT = ROOT / "outputs/tables"
OUT.mkdir(parents=True, exist_ok=True)
EXPECTED_ROWS = 171
EXPECTED_TYPES = {"Article": 89, "Conference paper": 77, "Review": 5}
EXPECTED_DOI = 164
EXPECTED_YEARS = (2014, 2026)
REQUIRED_COLUMNS = ["EID", "Year", "Document Type", "Title", "DOI", "Abstract", "Affiliations", "Author Keywords (Cleaned)", "Index Keywords (Cleaned)"]

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Place your authorised Scopus CSV at {INPUT}. The raw export is intentionally not distributed.")
    df = pd.read_csv(INPUT, low_memory=False)
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Required columns missing: {missing_columns}")
    years = pd.to_numeric(df["Year"], errors="coerce")
    types = {str(k): int(v) for k, v in df["Document Type"].fillna("[MISSING]").value_counts().items()}
    doi_present = int(df["DOI"].notna().sum())
    checks = {
        "row_count_171": len(df) == EXPECTED_ROWS,
        "unique_eids_171": int(df["EID"].nunique()) == EXPECTED_ROWS,
        "no_blank_eids": int(df["EID"].isna().sum()) == 0,
        "no_duplicate_eids": int(df["EID"].duplicated().sum()) == 0,
        "year_range_2014_2026": (int(years.min()), int(years.max())) == EXPECTED_YEARS,
        "no_missing_years": int(years.isna().sum()) == 0,
        "document_type_counts_expected": types == EXPECTED_TYPES,
        "doi_count_164": doi_present == EXPECTED_DOI,
        "abstracts_complete": int(df["Abstract"].notna().sum()) == EXPECTED_ROWS,
        "affiliations_complete": int(df["Affiliations"].notna().sum()) == EXPECTED_ROWS,
    }
    summary = {
        "rows": int(len(df)), "unique_eids": int(df["EID"].nunique()),
        "blank_eids": int(df["EID"].isna().sum()), "duplicate_eids": int(df["EID"].duplicated().sum()),
        "year_min": int(years.min()), "year_max": int(years.max()),
        "doi_present": doi_present, "doi_missing": int(df["DOI"].isna().sum()),
        "abstracts_present": int(df["Abstract"].notna().sum()),
        "affiliations_present": int(df["Affiliations"].notna().sum()),
        "author_keywords_populated": int(df["Author Keywords (Cleaned)"].notna().sum()),
        "index_keywords_populated": int(df["Index Keywords (Cleaned)"].notna().sum()),
        "document_types": types, "checks": checks, "all_checks_pass": all(checks.values()),
        "coverage_note": "2026 is partial-year coverage through 8 December 2026."
    }
    (OUT / "corpus_validation.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    if not summary["all_checks_pass"]:
        raise SystemExit("STOP: one or more fixed-corpus validation checks failed.")

if __name__ == "__main__":
    main()
