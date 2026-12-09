# Data dictionary and analytical conventions

## Primary identifiers
- `EID`: Scopus record identifier; expected to be nonblank and unique for all 171 records.
- `DOI`: Digital Object Identifier; 164 present in the validated corpus, seven missing.

## Bibliographic fields
- `Authors`, `Author full names`, `Author(s) ID`: author metadata. Prefer Scopus Author IDs for author-level analysis; abbreviated labels can be ambiguous.
- `Title`, `Year`, `Source title`, `Document Type`: publication metadata.
- `Cited by`: Scopus citation snapshot; record extraction date when reporting.

## Content fields
- `Abstract`: abstract-level evidence for content coding.
- `Author Keywords`: author-supplied keywords.
- `Index Keywords`: Scopus-indexed keywords.
- `Author Keywords (Cleaned)` and `Index Keywords (Cleaned)`: derived normalised fields. Analyse separately; never merge their counts.

## Affiliation fields
- `Affiliations` and `Authors with affiliations`: free-text affiliation information. Institutional rankings require additional harmonisation.
- Country contributions derived from affiliations are not the same as the geographical setting of a study.

## Important conventions
- The 2026 observations are partial-year coverage through 8 December 2026.
- Content coding based on titles and abstracts is rule-assisted and multiple-response.
- Reference strings require a validated parser; semicolon splitting does not reliably identify individual references.
- The fixed corpus is 171 records. Do not add or remove records in this project workflow.
