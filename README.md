# Deep learning for automated chromosome karyotyping: systematic review data and code

This repository contains the screening records, coded study tables, and analysis scripts behind the systematic review

> Lu C-H, Tseng J-J, Kuo C-E. *Computational Problems in Automated Chromosome Karyotyping: A Systematic Review of Deep-Learning Methods.* Manuscript submitted for publication, 2026.

A preprint of the full manuscript is available in [`paper/Lu2026_karyotyping_DL_review_preprint_v4.pdf`](paper/Lu2026_karyotyping_DL_review_preprint_v4.pdf) (version 4, 9 December 2026). It has not been peer reviewed. Version 4 corrects and extends version 3: the targeted search was run again with fixed query strings and its records were screened in two independent passes, which added ten studies; one meeting abstract was replaced by its journal version, one whose metaphase finder is not established as deep learning was removed, and one eligible study found during an internal review of the draft was added (222 included studies). The core set now also includes the metaphase-selection studies (139 core studies), seven core studies were recoded from open-access full texts, the model-family keyword dictionary was revised, and the clinical evaluations were appraised with QUADAS-2. The disclosure of how the study-level codes were made was corrected (version 3 called them manual codes), one author checked every code, and several statements were corrected after a further internal review. Versions 1 (28 November 2026), 2 (29 November 2026) and 3 (2 December 2026) remain in the repository history.

The review follows PRISMA 2020. Searches of Scopus, Web of Science Core Collection, IEEE Xplore, and PubMed (October 2026, publication years 2017–2026) returned 854 records. After 378 duplicates were removed, 476 records were screened, and 222 studies were included: 192 from the databases and 30 from other sources (14 from citation chasing and preprint servers, and 16 from a targeted search, run in December 2026 with fixed query strings, of meeting-abstract supplements and of methods that compare homologous chromosomes or detect anomalies). The files here reproduce the PRISMA counts (Fig. 2a), the quantitative analysis in Sect. 3, and Fig. 3 of the review.

## Contents

| Path | Description |
|---|---|
| `paper/` | Preprint of the review (PDF, version 4, not peer reviewed) |
| `data/search_strategy.md` | Complete search strings for Scopus, Web of Science, IEEE Xplore and PubMed, with field tags, year limits, search date and record counts, and the fixed query strings, results and screening of the targeted search |
| `data/screening_records.csv` | All 476 unique database records with the two screening passes (rule-based keyword screen and a screen by a large language model), the consensus decision, final status, task category, citation key in the review, and an author-check column marking the 128 records (disagreements, borderline records, and a random sample of concordant records) that one author (C.-E. K.) checked |
| `data/other_sources.csv` | Studies from other sources: the 18 reports from citation chasing and preprint servers (14 added), the 16 studies added by the targeted search, and one article seen on a vendor's website (not added), with the route and status of each |
| `data/targeted_search_records.csv` | All 1,088 records returned by the fixed-string targeted search of 4 December 2026 (S1, S1b and S2; OpenAlex and PubMed), matched against the records already handled by the review, with the screening decision, stage and reason for each new record |
| `data/targeted_search_decisions.csv` | Screening decisions for the 1,034 new records of the targeted search, made in two independent passes by a language model (Claude, Anthropic), with whether the passes agreed or were adjudicated |
| `data/prisma_counts.json` | Counts behind the PRISMA 2020 flow diagram and the inter-pass agreement (Cohen's κ = 0.66) |
| `data/included_studies.csv` | The 222 included studies (ID, origin, year, title, source, DOI, task category, source of the abstract used for coding) |
| `data/core_studies_manual.csv` | Study-level codes of the 139 core method studies discussed in Sects. 4.2 and 6–12: data source, testing on another site, six reporting items (split unit and five checklist items), and whether the full text was accessible. The codes were drafted by a language model (Claude, Anthropic) with a supporting quotation for each code and checked in a second pass of the model; one author (C.-E. K.) then checked every code against the study, including those of 17 studies added to the core set and 7 recoded from open-access full texts after an internal review of the draft, and changed none (Sect. 2.3 of the review) |
| `data/quadas2_clinical.csv` | QUADAS-2 risk-of-bias and applicability judgments for the 20 included clinical evaluations (two independent passes of the language model; the model settled the 16 disagreements, which are listed with the reasons; no author checked the judgments) |
| `data/llm_prompts_december2026.md` | Instructions given to the language model (Claude Opus 5.5) for the December 2026 screening, coding and QUADAS-2 appraisal |
| `docs/PRISMA_2020_checklist.md` | Where each PRISMA 2020 item is reported in the review |
| `results/` | Outputs used in the paper: `coded_studies.csv`, `summary.json`, `agreement.json`, `core_coded.json`, `core_summary.json` |
| `figures/` | Fig. 3 of the review (PDF and PNG) |
| `scripts/` | `targeted_search.py`, `fetch_abstracts.py`, `code_studies.py`, `core_coding.py`, `make_quant_figure.py` |

Abstract texts are not redistributed because they are copyrighted by their publishers. `scripts/fetch_abstracts.py` downloads them again by DOI from the public OpenAlex and Semantic Scholar APIs; only DOIs are sent.

## Coding scheme

**Abstract-level coding (all 222 studies).** A predefined keyword dictionary, given in full in `scripts/code_studies.py`, is applied to each study's title and abstract. It assigns the study to one or more of seven model families: CNN-based model (a convolutional network named as a classifier or as the backbone of a detector or segmentation network), segmentation network, object detector, transformer, generative model, contrastive/self-supervised/foundation/language model, and graph or recurrent model. The dictionary was revised in December 2026 after an internal review of the draft: U-Net, YOLO and other convolutional detectors and segmentation networks now count as CNN-based, and generic words such as "detector" and "self-attention" no longer assign a family. The family codes have not been validated against manual codes. Families describe the architectures or training schemes named in the abstract and overlap by construction; a Mask R-CNN study, for example, counts as CNN-based and as a segmentation network. A study can match several families or none (72 studies, 31 of them coded from the title alone), and family shares use all studies in a period as the denominator. It also records whether public or clinical (private) data are named, and flags mentions of external or cross-site validation, patient-level splitting, code release, specimen type, and banding method. Venue type comes from the OpenAlex source record. Studies are grouped into 2017–2020, 2021–2023, and 2024–2026 by the publication year in each study's database record (for the 30 studies from other sources, the year of the cited version).

**Study-level coding (139 core studies).** The core set is the included method studies discussed in Sects. 4.2 and 6–12. Codes come from the full text where it could be obtained (88 studies) and otherwise from the abstract and publisher's page (51). A language model (Claude, Anthropic) drafted each code with a supporting quotation from the study, and a second pass of the model checked the codes against the quotations. One author (C.-E. K.) then checked every code against the study, and no code was changed. Data source is coded as C (clinical or private data only, including data the authors collected and later released), P (public data only), B (both), or U (not reported or synthetic). Testing on another site is coded E when a model was tested, without training or adaptation on target data, on data from an institution, centre, or banding method that contributed no training data; A when it was tested there only after training or adapting it with target data; and N for internal or temporal testing only. The reporting items are split unit, number of patients, a correctness metric per metaphase or per case, abnormal cases in the evaluation, and code and data release. Core studies are dated by the year of the version consulted, so a study published online late in one year can fall in a different period than in the abstract-level coding. The core set excludes papers that only released a dataset and studies cited only for context.

**Agreement.** On the 139 core studies, the abstract-level keyword flags agree with the study-level codes for 89.2% of studies on testing on another site (E or A; Cohen's κ = 0.34) and 71.2% on the use of public data (κ = 0.25). Flagging no study would agree for 90.6% and 66.2% of studies, so the abstract-level flags are rough. `results/agreement.json` gives the 2 × 2 table for each item.

## Reproducing the analysis

Python 3.9 or later is required.

```bash
pip install -r requirements.txt
python scripts/targeted_search.py               # re-runs the targeted search (needs internet)
python scripts/fetch_abstracts.py                 # writes work/abstracts.json (needs internet)
python scripts/code_studies.py results_rerun      # abstract-level coding, summary and agreement
python scripts/core_coding.py results_rerun       # summary of the study-level codes
python scripts/make_quant_figure.py results_rerun figures/Fig3_rerun --print
```

To redraw Fig. 3 exactly as it appears in the manuscript, run `python scripts/make_quant_figure.py results figures/Fig3_check --print`. With the abstracts available when the review was written (OpenAlex for 169 studies, Semantic Scholar for 9, none for 44), `code_studies.py` reproduces `results/coded_studies.csv` exactly. The databases change over time, so a fresh download may return a slightly different set of abstracts.

## Licences

The code is released under the MIT License (`LICENSE`). The data tables and figure are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, `DATA_LICENSE.md`). Titles, DOIs, and venue names are bibliographic metadata of the cited works. The preprint in `paper/` is copyright of the authors (all rights reserved); the MIT and CC BY 4.0 licences do not apply to it.

## Contact

Chih-En Kuo, Institute of Data Science and Information Computing, National Chung Hsing University, Taichung, Taiwan (cekuo@nchu.edu.tw).
