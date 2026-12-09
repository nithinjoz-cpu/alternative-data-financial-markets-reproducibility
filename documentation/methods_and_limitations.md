# Methods, provenance and limitations

This repository supports a Scopus-based scientometric review using a fixed 171-record corpus. The repository scripts are an initial reproducibility scaffold. Each output should be regenerated and reconciled with the manuscript before publication.

## Established corpus facts
- 171 records and 171 unique EIDs.
- 2014–2026 publication years; 2026 partial through 8 December 2026.
- 89 articles, 77 conference papers and five reviews.
- 164 unique DOI values; seven records lack DOI.
- Abstracts and affiliation fields are present for all 171 records.
- Author keywords: 152 populated records, 891 assignments, 680 raw labels; cleaned vocabulary reported as 571 labels.
- Index keywords: 112 populated records, 1,952 assignments, 919 raw labels; cleaned vocabulary reported as 901 labels.

## Limitations that must remain explicit
- The exact historical search string/date and complete screening tracker have not been recovered in the project audit. Do not invent the screening flow or claim complete full-text assessment.
- Citation counts are time-stamped and exposure differs by publication year.
- Source title variants require harmonisation before definitive source rankings.
- Affiliations are free text; institutional rankings are provisional until harmonised.
- Reference-field parsing has not been validated sufficiently for complete co-citation or bibliographic-coupling claims.
- Abstract-level coding is rule-assisted; independent double coding and inter-rater reliability were not established.

## Required before a journal-facing release
1. Archive the exact search strategy and screening log if recovered.
2. Record Python and package versions, run date and script version.
3. Regenerate all manuscript tables and figures from the fixed CSV.
4. Verify all figures against tables and manuscript statements.
5. Review data redistribution permissions before public release.


## Author identity matching limitation
Author full-name strings and Scopus Author ID strings are split on semicolons and paired by position only when the two lists have equal lengths. Records with unequal list lengths are excluded from ID-linked productivity and co-authorship calculations and exported to `outputs/tables/author_name_id_mismatch_review.csv`. This is a conservative safeguard, not a resolution of author identity. The excluded records must be manually reconciled before claiming a complete author network.

## Implemented versus pending analyses
The current scripts implement corpus validation, annual publication and citation summaries, conservative source productivity, author-ID productivity/co-authorship, separate author/index keyword frequency, author-keyword co-occurrence, and affiliation export for manual review. They do not yet reproduce abstract-level thematic coding, Bradford/Lotka fitting, definitive source harmonisation, institution analysis, or a complete country collaboration analysis. These must be described as pending or separately documented, not as outputs of the current automated workflow.
