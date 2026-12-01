# Deep learning for automated chromosome karyotyping: systematic review data and code

This repository contains the screening records, coded study tables, and analysis scripts behind the systematic review

> Lu C-H, Tseng J-J, Kuo C-E. *Computational Problems in Automated Chromosome Karyotyping: A Systematic Review of Deep-Learning Methods.* Manuscript submitted for publication, 2026.

A preprint of the full manuscript is available in [`paper/Lu2026_karyotyping_DL_review_preprint_v3.pdf`](paper/Lu2026_karyotyping_DL_review_preprint_v3.pdf) (version 3, 2 December 2026). It has not been peer reviewed. Version 3 corrects and extends version 2: the core studies were recoded from the full texts (124 studies, with testing on another site in three categories), seven studies found by a targeted search were added and one ineligible study was removed (213 included studies), and several factual errors were corrected. Versions 1 (28 November 2026) and 2 (29 November 2026) remain in the repository history.

The review follows PRISMA 2020. Searches of Scopus, Web of Science Core Collection, IEEE Xplore, and PubMed (October 2026, publication years 2017–2026) returned 854 records. After 378 duplicates were removed, 476 records were screened, and 213 studies were included: 192 from the databases and 21 from other sources (14 from citation chasing and preprint servers, and 7 identified in December 2026 by a targeted search of meeting-abstract supplements and of methods that compare homologous chromosomes). The files here reproduce the PRISMA counts (Fig. 2a), the quantitative analysis in Sect. 3, and Fig. 3 of the review.

## Contents

| Path | Description |
|---|---|
| `paper/` | Preprint of the review (PDF, version 3, not peer reviewed) |
| `data/search_strategy.md` | Complete search strings for Scopus, Web of Science, IEEE Xplore and PubMed, with field tags, year limits, search date and record counts |
| `data/screening_records.csv` | All 476 unique database records with the two screening passes (rule-based keyword screen and LLM-assisted reviewer screen), the consensus decision, final status, task category, and citation key in the review |
| `data/other_sources.csv` | The 21 studies from other sources, with the route by which each was found |
| `data/prisma_counts.json` | Counts behind the PRISMA 2020 flow diagram and the inter-pass agreement (Cohen's κ = 0.66) |
| `data/included_studies.csv` | The 213 included studies (ID, origin, year, title, source, DOI, task category, source of the abstract used for coding) |
| `data/core_studies_manual.csv` | Manual codes of the 124 core method studies discussed in Sects. 6–12: data source, testing on another site, five reporting-checklist items, and whether the full text was accessible |
| `results/` | Outputs used in the paper: `coded_studies.csv`, `summary.json`, `agreement.json`, `core_coded.json`, `core_summary.json` |
| `figures/` | Fig. 3 of the review (PDF and PNG) |
| `scripts/` | `fetch_abstracts.py`, `code_studies.py`, `core_coding.py`, `make_quant_figure.py` |

Abstract texts are not redistributed because they are copyrighted by their publishers. `scripts/fetch_abstracts.py` downloads them again by DOI from the public OpenAlex and Semantic Scholar APIs; only DOIs are sent.

## Coding scheme

**Abstract-level coding (all 213 studies).** A predefined keyword dictionary, given in full in `scripts/code_studies.py`, is applied to each study's title and abstract. It assigns the study to one or more of seven model families: CNN classifier, segmentation network, object detector, transformer, generative model, self-supervised/foundation/language model, and graph or recurrent model. A study can match several families or none (62 studies, 28 of them coded from the title alone), and family shares use all studies in a period as the denominator. It also records whether public or clinical (private) data are named, and flags mentions of external or cross-site validation, patient-level splitting, code release, specimen type, and banding method. Venue type comes from the OpenAlex source record. Studies are grouped into 2017–2020, 2021–2023, and 2024–2026 by the publication year in each study's database record (for the 21 studies from other sources, the year of the cited version).

**Full-text coding (124 core studies).** The core set is the included method studies discussed in Sects. 6–12. Codes come from the full text where it was accessible (75 studies) and otherwise from the abstract and publisher's page (49). Data source is coded as C (clinical or private data only, including data the authors collected and later released), P (public data only), B (both), or U (not reported or synthetic). Testing on another site is coded E when a model was tested, without training or adaptation on target data, on data from an institution, centre, or banding method that contributed no training data; A when it was tested there only after training or adapting it with target data; and N for internal or temporal testing only. The reporting items are split unit, number of patients, a correctness metric per metaphase or per case, abnormal cases in the evaluation, and code and data release. Core studies are dated by the year of the version consulted, so a study published online late in one year can fall in a different period than in the abstract-level coding. The core set excludes papers that only released a dataset and studies cited only for context.

**Agreement.** On the 124 core studies, the abstract-level keyword coding agrees with the manual coding for 88.7% of studies on testing on another site (E or A) and 69.4% on the use of public data.

## Reproducing the analysis

Python 3.9 or later is required.

```bash
pip install -r requirements.txt
python scripts/fetch_abstracts.py                 # writes work/abstracts.json (needs internet)
python scripts/code_studies.py results_rerun      # abstract-level coding, summary and agreement
python scripts/core_coding.py results_rerun       # summary of the manual full-text codes
python scripts/make_quant_figure.py results_rerun figures/Fig3_rerun --print
```

To redraw Fig. 3 exactly as it appears in the manuscript, run `python scripts/make_quant_figure.py results figures/Fig3_check --print`. With the abstracts available when the review was written (OpenAlex for 163 studies, Semantic Scholar for 9, none for 41), `code_studies.py` reproduces `results/coded_studies.csv` exactly. The databases change over time, so a fresh download may return a slightly different set of abstracts.

## Licences

The code is released under the MIT License (`LICENSE`). The data tables and figure are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, `DATA_LICENSE.md`). Titles, DOIs, and venue names are bibliographic metadata of the cited works. The preprint in `paper/` is copyright of the authors (all rights reserved); the MIT and CC BY 4.0 licences do not apply to it.

## Contact

Chih-En Kuo, Institute of Data Science and Information Computing, National Chung Hsing University, Taichung, Taiwan (cekuo@nchu.edu.tw).
