# Alternative Data in Financial Markets: Scientometric Review

Reproducibility workspace for the manuscript **“Alternative Data in Financial Markets: A Comprehensive Scientometric Review of Research Evolution, Intellectual Structure and Emerging Directions.”**

## Fixed analytical boundary
- 171 Scopus records; 171 unique EIDs.
- Publication years: 2014–2026; 2026 is partial coverage through 8 December 2026.
- Document types: 89 articles, 77 conference papers and 5 reviews.
- The corpus is a fixed analytical boundary. Do not add or remove records in this workflow. The validation script stops if any predefined boundary check fails.

## Important data-access note
The Scopus export may be subject to database licensing and redistribution restrictions. The repository therefore does **not** include the raw Scopus CSV. Place your authorised local copy at:

`data/input/Stage6_Final_171_Corpus_KeywordCleaned.csv`

Do not commit this file to a public GitHub repository unless you have confirmed that redistribution is permitted. `.gitignore` excludes it by default. Derived aggregate tables and figures can be shared where permitted.

## Quick start
1. Install Python 3.10 or later.
2. Create an environment and install dependencies:
   `python -m pip install -r requirements.txt`
3. Place the authorised CSV in `data/input/` using the exact filename above.
4. Run:
   `python scripts/run_all.py`
5. Review outputs in `outputs/tables/` and `outputs/figures/`.

## Scripts
- `validate_corpus.py`: enforces the fixed 171-record boundary, EID uniqueness, year range, document-type counts, DOI count, abstract completeness and affiliation completeness.
- `publication_profile.py`: generates annual publication counts, document-type summary, citation summary and an annual-output chart.
- `keyword_profile.py`: analyses author keywords and index keywords separately. It does not merge the two vocabularies.
- `source_analysis.py`: produces conservative source productivity and a source-title variant review file; no speculative journal harmonisation.
- `author_analysis.py`: builds author productivity and co-authorship from Scopus Author IDs; records with mismatched author-name/ID list lengths are excluded and exported to `author_name_id_mismatch_review.csv`.
- `keyword_network.py`: creates a GraphML author-keyword co-occurrence network using a minimum document frequency of three.
- `country_affiliation_review.py`: exports affiliations for documented country harmonisation; it does not guess country identities.
- `run_all.py`: executes the configured workflows in sequence.

## Reproducibility principles
- Preserve the original Scopus fields.
- Keep author keywords and index keywords separate.
- Treat citations as a time-stamped snapshot.
- Treat 2026 as partial-year coverage.
- Do not infer the missing historic screening pathway from arithmetic.
- Do not claim full-text screening, independent double coding or complete citation-network reconstruction unless separately documented.
- Institution names require harmonisation before definitive institutional rankings.
- Reference parsing requires a validated parser; semicolon splitting is not a valid reference parser.

## Current reproducibility status\nThe scripts reproduce the validation, annual output, document-type and citation summaries, conservative source productivity, author-ID productivity/co-authorship, separate keyword frequency tables, and the author-keyword co-occurrence network. Abstract-level thematic coding, Bradford/Lotka fitting, full source-title harmonisation, institution analysis and complete country analysis are not yet automated in this repository. Do not treat those manuscript analyses as independently reproduced by this script bundle.\n\n## Citation
A Zenodo DOI should be added here after a public release has been created and archived. Do not invent a DOI before publication.
