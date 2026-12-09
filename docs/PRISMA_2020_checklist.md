# PRISMA 2020 checklist

Where each item of the PRISMA 2020 statement (Page et al., BMJ 2021) is reported in the review (version 4,
9 December 2026). Section, table and figure numbers refer to the manuscript; "Repository" refers to this repository.

| Section and item | # | Location |
|---|---|---|
| **Title** | 1 | Title ("A Systematic Review of Deep-Learning Methods") |
| **Abstract** | 2 | Abstract (unstructured, as the journal asks; names PRISMA 2020, the sources, the number of included studies, the main findings and the implications for laboratories) |
| **Introduction**: rationale | 3 | Sect. 1, Table 1 |
| Objectives | 4 | Sect. 1 (four contributions) |
| **Methods**: eligibility criteria | 5 | Sect. 2.1 |
| Information sources | 6 | Sects. 2.1 and 2.2 (four databases searched on 15 October 2026; citation chasing; arXiv; targeted search on 4 December 2026); Repository `data/search_strategy.md` |
| Search strategy | 7 | Sect. 2.1; Repository `data/search_strategy.md` (all strings, fields, limits), `scripts/targeted_search.py` |
| Selection process | 8 | Sect. 2.2 (two screening passes, language-model use, author check of 128 records); Repository `data/screening_records.csv`, `data/targeted_search_decisions.csv`, `data/llm_prompts_december2026.md` |
| Data collection process | 9 | Sect. 2.3 (model-drafted codes with quotations, second model pass, author check of all 139 core studies) |
| Data items | 10a–b | Sect. 2.3 (two variables and six reporting items; abstract-level dictionary) |
| Study risk of bias assessment | 11 | Sect. 2.3 (reporting checklist, Table 4); Sect. 12.2 and Table 16 (QUADAS-2 for the 20 clinical evaluations, two independent passes) |
| Effect measures | 12 | Not applicable: no effect estimates were pooled; results are counts and shares (Sect. 3) and reported study metrics (Tables 5, 8–15) |
| Synthesis methods | 13a–f | Sect. 2.3 and Sect. 3 (descriptive counts by period; no meta-analysis, because tasks, datasets and metrics differ; no sensitivity analysis) |
| Reporting bias assessment | 14 | Sect. 14 (qualitative discussion only) |
| Certainty assessment | 15 | Not performed (no pooled outcome); stated in Sect. 14 |
| **Results**: study selection | 16a | Sect. 2.2, Fig. 2a; Repository `data/prisma_counts.json` |
| Excluded studies | 16b | Sect. 2.2 (three reports excluded at eligibility, five reports from other sources not added, with reasons: four from citations and preprints, one from a vendor's website); Repository `data/screening_records.csv`, `data/other_sources.csv` |
| Study characteristics | 17 | Tables 5, 6 and 8–15; Repository `data/included_studies.csv` (all 222 included studies) |
| Risk of bias in studies | 18 | Table 4 (core studies); Table 16 (clinical evaluations) |
| Results of individual studies | 19 | Tables 5, 8–13 and 15 |
| Results of syntheses | 20a–d | Sect. 3 (Figs. 2b and 3, Tables 2–4) |
| Reporting biases | 21 | Sect. 14 |
| Certainty of evidence | 22 | Not assessed |
| **Discussion** | 23a–d | Sects. 13 and 15 (interpretation, implications); Sect. 14 (limitations of the evidence and of the review process) |
| **Other information**: registration and protocol | 24a–c | Sect. 2.1 (not registered; no protocol published) |
| Support | 25 | Declarations (Funding) |
| Competing interests | 26 | Declarations (Competing interests) |
| Availability of data, code and other materials | 27 | Declarations (Data availability, Code availability); this repository |
