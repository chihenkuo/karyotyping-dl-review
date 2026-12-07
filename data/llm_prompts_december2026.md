# Language-model prompts, December 2026

The targeted search screening, the study-level coding of the studies added or recoded in December 2026, and the
QUADAS-2 appraisal were carried out with Claude Opus 5.5 (Anthropic, model claude-opus-5-5) in December 2026.
Each pass ran as an independent agent that read the records or reports itself (title, abstract, and where needed the
publisher's page or full text) and returned structured decisions with reasons and quotations. The instructions
below are copied from the workflow scripts; file paths are replaced by placeholders. The model version used for
the October 2026 database screening was not recorded.

## Eligibility criteria given to both screening passes of the targeted search (S1 and S2)

```
ELIGIBILITY CRITERIA of the review (a systematic review of deep learning for chromosome karyotype image analysis):
INCLUDE a study only if ALL hold: (1) it analyzed images of HUMAN metaphase or prometaphase chromosomes (karyotype / karyogram / metaphase spread / banded chromosome images); (2) it used deep learning (CNN, U-Net, YOLO, R-CNN, transformer, GAN, Siamese/contrastive network, autoencoder, etc.) for at least one step of the karyotyping pipeline (metaphase finding, segmentation, detection, classification, straightening, abnormality detection, end-to-end systems), OR released a dataset for such work, OR (for clinical evaluations) evaluated an AI-based (deep-learning) karyotyping system in a laboratory; (3) it reported a quantitative evaluation (numbers).
EXCLUDE: non-human karyotypes (plants, fish, reptiles, insects, animals); genome sequencing, NIPT, microarray or copy-number analysis without chromosome images; chromatin/Hi-C, cell-cycle, oocyte/embryo, meiosis or interphase imaging; methods without deep learning (classical image processing, SVM/kNN on handcrafted features only, fuzzy logic without a neural network); other cytogenetic assays (dicentric scoring for radiation biodosimetry, sister chromatid exchange, cohesion defects, extrachromosomal DNA, micronuclei, FISH-only); reviews, surveys, editorials, theses summaries without new results, book front matter; fetal ultrasound or face images; conference ABSTRACTS (meeting abstracts) count ONLY when they report results of a clinical evaluation of AI-assisted karyotyping (a meeting abstract describing a method without a clinical evaluation is excluded); when a conference paper was later extended into a journal article, only the journal article counts; live-cell imaging studies count only if they segment or identify human mitotic chromosomes with deep learning and evaluate quantitatively.
PUBLICATION WINDOW: published from 1 January 2017 to 31 October 2026. A record first published (online) after 31 October 2026 is excluded with reason "published after the review window". OpenAlex gives 2026-01-01 or 2025-01-01 as a placeholder date for some supplements; check the real date when it matters.
DUPLICATES / VERSIONS: compare every possibly relevant record with <file> (the 213 studies already included; columns id, year, task, doi, title) and <file> (database records already excluded). If a record is another version (preprint, conference version, erratum, duplicate DOI) of an included study, decide exclude with reason "version of included study <id>" and fill duplicate_of. If it is a version of an already-excluded record, exclude with that record's reason and mention the RID.
REASON CATEGORIES for excludes (use one of these exact phrases at the start of reason, then optional detail): "not human chromosome images"; "non-human karyotype"; "other cytogenetic assay"; "no deep learning"; "review or non-research item"; "conference abstract without clinical evaluation results"; "no quantitative evaluation"; "published after the review window"; "version of included study"; "not retrievable and eligibility unclear".
For an include, set task to one of: Classification; Segmentation; Detection; Abnormality detection; System / clinical evaluation; Metaphase; Straightening; Dataset; Cross-site / generalization.
```

## Tools and procedure for the first screening pass

```
Each record in the TSV has an ID (OpenAlex work ID like W123 or PMIDnnn). To read the stored abstract of records run: python "<file>" <ID> [<ID> ...] (prints JSON with title, venue, type, doi, publication_date, abstract). If the abstract is missing or does not settle eligibility, look at the publisher page via the DOI (WebFetch https://doi.org/<doi>), PubMed, Crossref (https://api.crossref.org/works/<doi>), Semantic Scholar API, or arXiv. Do NOT call the OpenAlex API (its shared daily budget is nearly used). Do not download PDFs to disk except into <file>/ if really needed.
```

## Criteria for the independent second title pass

```
ELIGIBILITY CRITERIA (systematic review of deep learning for human chromosome karyotype image analysis): include only studies that (1) analyzed images of HUMAN metaphase or prometaphase chromosomes (karyotype, karyogram, metaphase spread, banded chromosome images); (2) used deep learning for at least one step of the karyotyping pipeline, released a dataset for such work, or evaluated an AI (deep-learning) karyotyping system in a laboratory; (3) reported quantitative results; (4) were published 1 January 2017 to 31 October 2026. Meeting abstracts count only if they report results of a clinical evaluation of AI-assisted karyotyping. Exclude non-human karyotypes, genomics/NIPT/CNV without chromosome images, chromatin/meiosis/interphase/oocyte imaging, methods without deep learning, other cytogenetic assays (radiation dicentrics, SCE, micronuclei, FISH only), reviews and non-research items, fetal ultrasound or face images.
```

## Criteria for the two passes over the S1b records

```
ELIGIBILITY CRITERIA (systematic review of deep learning for human chromosome karyotype image analysis): include only studies that (1) analyzed images of HUMAN metaphase or prometaphase chromosomes (karyotype, karyogram, metaphase spread, banded chromosome images); (2) used deep learning (CNN, DNN, U-Net, transformer, etc.) for at least one step of the karyotyping pipeline, released a dataset for such work, or evaluated a karyotyping system whose deep-learning basis is stated in the report or documented by the vendor for that step; "AI-based" alone is not enough unless the system is documented as deep learning; (3) reported quantitative results; (4) were published 1 January 2017 to 31 October 2026. Meeting abstracts count ONLY if they report results of a clinical or laboratory evaluation of AI-assisted karyotyping (a method description without evaluation results, or a single-patient case report, is excluded). Exclude: non-human karyotypes; genomics, NGS, optical genome mapping, FISH-only, flow cytometry, NIPT or copy-number analysis without chromosome images; prognostic machine-learning models built on karyotype results (ISCN strings or cytogenetic risk categories) rather than chromosome images; interphase/oocyte/meiosis/chromatin imaging; methods without deep learning; other cytogenetic assays (radiation dicentrics, SCE, micronuclei); reviews and non-research items.
Reason categories for exclusion (start the reason with one): "not human chromosome images"; "non-human karyotype"; "other cytogenetic assay"; "no deep learning"; "review or non-research item"; "conference abstract without clinical evaluation results"; "no quantitative evaluation"; "published after the review window"; "version of included study"; "not retrievable and eligibility unclear".
Already-included studies are listed in <file> (plus burnside2026gimo, xu2023gimo, steele2025gimo, steele2026gimo, avenarius2025gimo, ardila2025cancergenet, alonso2025soho, haferlach2020); a record that is another version of an included study is excluded as "version of included study <id>".
```

## Study-level code definitions given to the coding and checking passes

```
Study-level code definitions (apply exactly):
- data_source: C = clinical or private data only (including data the authors collected and later released); P = public data only; B = both; U = not reported or synthetic.
- external_validation: E = a model tested, without training or adaptation on target data, on data from an institution, center, or banding method that the report states (or makes clear) contributed no training data; A = tested there only after training or adapting with target data; N = internal or temporal testing only, or not established. If a study reports both a direct test and an adapted test on another site, code E and say so in the notes.
- split_unit: patient / image / chromosome / not reported / not applicable (not applicable only when the authors trained no model).
- patients_reported: Y if the number of patients, cases or specimens is reported.
- image_or_case_metric: Y if a correctness measure per metaphase or per case is reported (share of metaphases/images fully correct, case-level diagnosis). Per-chromosome accuracy averaged over cases does NOT count. For metaphase-selection studies, image-level classification of whole metaphase spreads (analyzable vs not) DOES count as a per-image correctness measure only if it is the share of images correctly classified.
- abnormal_cases: Y if abnormal karyotypes were in the evaluation.
- code_released, data_released: Y/N (data_released = the study's own data publicly released).
- access: "full text" if you read the complete paper; otherwise "abstract only".
- year: year of the version consulted.
```

## QUADAS-2 guide given to both appraisal passes

```
QUADAS-2 (Whiting et al., Ann Intern Med 2011) adapted to evaluations of AI-assisted karyotyping. For each study judge risk of bias (low / high / unclear) in four domains and applicability concerns (low / high / unclear) in the first three.
1. Participant (case/specimen) selection. Signalling: consecutive or random series? case-control or enriched design avoided? inappropriate exclusions avoided (e.g., only normal karyotypes when the claim concerns abnormal ones, or excluding poor-quality metaphases)? Applicability: do the specimens (type, banding, abnormality spectrum) match routine laboratory use?
2. Index test (the AI-assisted system). Signalling: interpreted without knowledge of the reference result? thresholds, software version and editing rules prespecified? is the output evaluated unedited, or after human correction (state which)? Applicability: does the index test as conducted match how it would be used in practice?
3. Reference standard. Signalling: likely to classify the karyotype correctly (expert cytogeneticist, confirmatory FISH/CMA where relevant)? interpreted without knowledge of the AI output, and independent of the AI (no incorporation, e.g., an AI-assisted reading used as reference)? Applicability: does the target condition defined by the reference match the review question?
4. Flow and timing. Signalling: all cases received the same reference standard? all cases included in the analysis? paired comparison on the same cases/metaphases, or different cohorts?
Studies that report only time or workflow outcomes without a correctness comparison are still appraised, but say "efficiency outcome only" in the notes; for them the reference-standard domain concerns the comparator workflow (manual or earlier software).
Be strict and evidence-based; use "unclear" when the report does not give the information (common for meeting abstracts). Read the full report where possible (Genetics in Medicine Open abstracts at gimopen.org / ScienceDirect; Cancer Genetics, HTCT, Blood abstracts; PMC full texts; built-in browser tools mcp__Claude_Browser__* can be loaded with ToolSearch if WebFetch is blocked; do not use the OpenAlex API; do not try to pass CAPTCHAs).
```
