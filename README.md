# Alternative Data in Financial Markets: Scientometric Review

Reproducibility workspace for the manuscript **“Alternative Data in Financial Markets: A Comprehensive Scientometric Review of Research Evolution, Intellectual Structure and Emerging Directions.”**

## Fixed analytical boundary
- 171 Scopus records with 171 unique EIDs.
- Publication years: 2014–2026; 2026 is partial coverage through 8 December 2026.
- Document types: 89 articles, 77 conference papers and 5 reviews.
- The corpus is a fixed analytical boundary. Do not add or remove records in this workflow.

## Important data-access note
The raw Scopus export is not included because database licensing and redistribution permissions must be respected. Place an authorised local copy at:

`data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv`

Do not commit the CSV to a public repository unless redistribution is explicitly permitted. The repository cannot independently recreate the historical retrieval because the exact search query, search date, filters and complete screening log have not been recovered.

## Quick start
1. Install Python 3.10 or later.
2. Install the packages listed in `requirements.txt`: `python -m pip install -r requirements.txt`.
3. Place the authorised CSV in `data/input/` using the exact filename above.
4. Run `python scripts/run_all.py`.
5. Review outputs in `outputs/tables/`, `outputs/figures/` and `outputs/networks/`.

## Scripts currently included
- `validate_corpus.py`: checks the 171-record boundary, EID uniqueness, year range, document-type counts, DOI count, abstract completeness and affiliation completeness.
- `publication_profile.py`: generates annual publication counts, document-type summary, citation summary and an annual-output chart.
- `source_analysis.py`: creates a conservative source-productivity table and a source-title variant-review file after case and whitespace normalisation. It does not make identity-based journal merges.
- `author_analysis.py`: uses Scopus Author IDs to create author-productivity and co-authorship outputs; records with unequal author-name/ID list lengths are flagged and excluded. The current author-ID validation audit reports zero such alignment failures.
- `keyword_profile.py`: produces author-keyword and index-keyword frequency tables separately.
- `keyword_network.py`: constructs a thresholded author-keyword co-occurrence graph and GraphML file. It does not run Louvain community detection or reproduce thematic-evolution figures.
- `country_affiliation_review.py`: exports affiliation strings for manual country harmonisation; it does not infer countries or generate the final country-collaboration analysis.
- `run_all.py`: runs the scripts listed above in sequence.

## What is not yet reproduced end-to-end
The current scripts are a reproducibility scaffold, not a complete end-to-end replication package. The following manuscript analyses remain in separate audit workbooks or require additional code and verification: historical search and screening reconstruction; rule-assisted abstract coding; Louvain community detection and thematic evolution; Bradford zoning; descriptive Lotka analysis; final source-title decision log; institution harmonisation; and country-level harmonisation and collaboration analysis. Do not describe these components as outputs of `run_all.py`.

## Reproducibility and interpretation rules
- Preserve the original Scopus fields and the fixed 171-record corpus.
- Keep author keywords and index keywords separate.
- Treat citation counts as a time-stamped snapshot with unequal citation windows.
- Treat 2026 as partial-year coverage.
- Do not invent the unrecovered historical search or screening pathway.
- Do not claim full-text screening, independent double coding or inter-rater reliability.
- Treat affiliation countries as author locations, not study settings.
- Treat institution extraction as provisional until names are harmonised.
- Do not use the exploratory reference parser to claim complete references, cited-source rankings, co-citation or bibliographic coupling.

## Software environment
`requirements.txt` currently specifies minimum package versions rather than a fully locked environment. Before an archival release, record the exact Python and package versions used for the final reproduction run and preserve the corresponding environment file.

## Licence and archival status
No reuse licence has been selected. Public visibility of this repository does not by itself grant permission to reuse its contents. A Zenodo DOI should be added only after the licence, included materials and release contents have been checked and an archive has actually been created.

## Citation
Please cite the archived release after a Zenodo DOI has been created. Do not invent or cite a DOI before publication.
