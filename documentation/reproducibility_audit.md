# Reproducibility audit and status

**Audit date:** 11 December 2026  
**Repository:** https://github.com/nithinjoz-cpu/alternative-data-financial-markets-reproducibility

## Overall assessment

The repository is a **partial reproducibility package**, not a complete end-to-end replication package. The fixed analytical corpus and several quantitative workflows can be rerun from an authorised local copy of the Scopus export. The historical retrieval and screening pathway cannot currently be reconstructed, and a number of manuscript analyses remain in separate audit workbooks or manual harmonisation workflows rather than in the public scripts.

This distinction should be retained in the manuscript and in any data-availability statement.

## Fixed corpus and input identification

The analytical boundary is the fixed 171-record Scopus corpus:

- 171 records and 171 unique EIDs.
- 164 non-empty DOI values; seven records have no DOI.
- 89 articles, 77 conference papers and five reviews.
- Publication years 2014–2026; 2026 is partial coverage through 8 December 2026.
- Abstract and affiliation fields are present for all 171 records.
- All final records were marked INCLUDE in the Stage5C eligible dataset; the Stage5C and Stage6 final EID sets match.

**Input SHA-256 for the verified local corpus file:**  
`71bedfecb7ca9594a416f7f6509257e29fde76c4ace36301aec1d2924f3324d3`

The raw Scopus CSV is not distributed in this repository. Users must supply a lawfully obtained copy of the same export. Without that file, the numerical workflows cannot be rerun.

## Historical search and screening: not reproducible

The original Scopus search string, search date, filters and row-level screening tracker have not been recovered. Project notes contain preliminary figures (551 retrieved; 62 document-type/publication-status exclusions; 291 abstract-screening exclusions; 167 advanced to further assessment; 31 held), but the transition from those counts to the fixed 171-record corpus cannot be verified.

Consequently:

- The public repository cannot recreate the original Scopus search.
- The screening pathway cannot be independently reconstructed.
- No PRISMA flow should be generated from inferred or arithmetically adjusted counts.
- The paper must not claim that all 167 records underwent full-text screening or infer the final disposition of the 31 held records.

The 171-record analytical corpus remains frozen; this limitation concerns its historical retrieval provenance, not the current identity validation of the retained records.

## Reproducibility coverage

| Analysis | Current status in public scripts | Treatment |
|---|---|---|
| Fixed corpus validation | Implemented | Rerunnable with authorised CSV |
| Annual output and document-type profile | Implemented | Rerunnable |
| Scopus citation summary | Implemented | Rerunnable; cite snapshot is export-dependent |
| Conservative publication-source counts | Implemented | Rerunnable; identity-based source merges are not performed |
| Author productivity and co-authorship | Implemented | Rerunnable using Scopus Author IDs |
| Author/index keyword frequency | Implemented separately | Rerunnable |
| Thresholded author-keyword co-occurrence graph | Implemented | GraphML output is rerunnable |
| Louvain keyword communities and seed sensitivity | Not implemented in current public scripts | Separate audit analysis; do not say `run_all.py` reproduces it |
| Abstract-level thematic/content coding | Not implemented as a public script | Rule-assisted/reconciled workbook; title/abstract only |
| Thematic evolution and period prevalence | Not implemented in current public scripts | Separate audit analysis |
| Bradford zoning and source-title decisions | Not implemented in current public scripts | Separate source-analysis workbooks |
| Lotka-type productivity description | Not implemented in current public scripts | Separate author-productivity audit; report descriptively |
| Institution harmonisation | Not implemented | Provisional extraction only |
| Final country extraction and collaboration network | Not implemented end-to-end | Separate affiliation harmonisation and analysis |
| All final manuscript charts and tables | Not implemented as one automated pipeline | Outputs should be reconciled individually against their source tables |

## Data-cleaning and analytical decisions

- Scopus Author IDs, rather than abbreviated author names alone, are the basis for author-level identity. The Stage5C validation summary reports 549 author-document contributions, 532 unique Author IDs, zero author-ID/EID duplicate pairs and zero author-ID/full-name positional alignment failures. One Author ID has two full-name forms and is treated as one identity.
- The source inventory retains 141 distinct raw source-title strings. Seventeen similar-title pairs were reviewed; no merges were made because lexical similarity did not establish source identity.
- Author keywords and index keywords remain separate because they are distinct metadata fields with different coverage and origins.
- Country contributions refer to author-affiliation locations, not the empirical study settings.
- Institution names remain provisional until fully harmonised.
- Abstract coding is rule-assisted and reconciled, based on title and abstract evidence. It was not independently double-coded, and no inter-coder reliability statistic was calculated.
- The Scopus References field is present for all records but is unstructured free text. Separate exploratory parsing workbooks contain inconsistent diagnostic counts; this discrepancy has not been resolved. The parser is not accepted as a validated reference-level dataset. Cited-source rankings, co-citation, bibliographic coupling and complete local-citation networks are excluded. Scopus “Cited by” values are retained separately as record-level citation indicators.

## Verification environment

A refreshed local v3 package was assembled using the currently inspected GitHub script versions, the updated README and methods documentation, and the reproducibility audit. The authorised local CSV was supplied only during testing and then removed from the package. The full configured workflow completed successfully in this refreshed local snapshot. The exact GitHub repository itself was inspected file by file; the v3 package is the downloadable tested snapshot. The following environment was used for the v3 verification run:

- Python 3.13.5
- pandas 2.2.3
- NumPy 2.3.5
- Matplotlib 3.10.8
- NetworkX 3.6.1

The corpus-validation script passed its predefined checks, and the configured scripts completed. This confirms execution of the included scripts in that verification environment; it does **not** verify analyses that are not implemented in those scripts. The current `requirements.txt` specifies minimum versions and is not a locked dependency environment.

## Outstanding work before a citable archival release

1. Recover the original search strategy, export metadata and record-level screening decisions if they still exist. Otherwise, preserve the limitation and avoid an unsupported flow diagram.
2. Decide how the analyses currently held in separate workbooks will be preserved and versioned alongside the public scripts, subject to Scopus licensing.
3. Reconcile conflicting reference-parser diagnostics; continue to exclude invalid reference-network outputs.
4. Regenerate manuscript tables and figures from the fixed corpus and retain a traceable input-to-output audit.
5. Pin the final Python/package environment and record the repository commit and input checksum for the archival run.
6. Resolve the repository licence and data redistribution conditions. No open-source licence has been selected; public GitHub visibility does not grant reuse permission.
7. Create a GitHub release and Zenodo archive only after the contents, licence and metadata are ready. Do not cite a DOI until it exists.


**v3 package SHA-256:** `f49d31da766ee8c37ef7ee0f2f46302e219342114ee4f8f3fdde3a76c51e2c97`
