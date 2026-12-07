# Search strategy

Complete search strings for the four databases searched for the review (PRISMA 2020 item 7). All searches covered
publication years 2017 to 2026 and were run on 15 October 2026. No language or document-type limits were applied in
the queries; reviews, editorials, conference front matter and non-English records were handled at screening
(`screening_records.csv`). The review was not registered, and no protocol was published in advance.

| Database | Fields searched | Year limit | Records |
|---|---|---|---|
| Scopus | Title, abstract, keywords (TITLE-ABS-KEY) | PUBYEAR > 2016 AND PUBYEAR < 2027 | 431 |
| Web of Science Core Collection | Topic (TS: title, abstract, author keywords, Keywords Plus) | PY=(2017-2026) | 170 |
| IEEE Xplore | All Metadata (command search) | Publication year range 2017–2026 | 125 |
| PubMed | Title/abstract ([tiab]) | 2017:2026[dp] | 128 |
| **Total** | | | **854** (476 after removing 378 duplicates) |

The record counts are those reported by each database at export. The `Databases` column of `screening_records.csv`
sums to 847, not 854, because 7 exported records were duplicates within one database: Scopus exported the same
proceedings front-matter record (30th International Conference on Artificial Neural Networks, ICANN 2021) five times,
and 3 further within-database duplicates (1 in Scopus, 2 in PubMed) were removed during deduplication. The 378
duplicates removed are these 7 plus 371 records found in more than one database.

Each query combines a chromosome-image block with a deep-learning block. The term lists are the same in all four
databases; only the field tags and wildcard syntax differ.

## Scopus (Advanced document search)

```
TITLE-ABS-KEY ( karyotyp* OR metaphase OR "chromosome image*" OR "chromosome classification" OR "chromosome segmentation" OR "chromosome detection" OR "chromosome recognition" OR "chromosome identification" OR "chromosome straightening" OR "chromosome enumeration" OR "chromosome counting" OR "chromosome cluster*" OR "overlapping chromosome*" OR "banded chromosome*" OR "G-banding" OR "G-banded" ) AND TITLE-ABS-KEY ( "deep learning" OR convolutional OR "neural network*" OR transformer* OR "generative adversarial" OR "U-Net" OR yolo OR "R-CNN" OR "artificial intelligence" OR "domain adaptation" OR "foundation model*" OR "self-supervised" ) AND PUBYEAR > 2016 AND PUBYEAR < 2027
```

## Web of Science Core Collection (Advanced search)

```
TS=(karyotyp* OR metaphase OR "chromosome image*" OR "chromosome classification" OR "chromosome segmentation" OR "chromosome detection" OR "chromosome recognition" OR "chromosome identification" OR "chromosome straightening" OR "chromosome enumeration" OR "chromosome counting" OR "chromosome cluster*" OR "overlapping chromosome*" OR "banded chromosome*" OR "G-banding" OR "G-banded") AND TS=("deep learning" OR convolutional OR "neural network*" OR transformer* OR "generative adversarial" OR "U-Net" OR YOLO OR "R-CNN" OR "artificial intelligence" OR "domain adaptation" OR "foundation model*" OR "self-supervised") AND PY=(2017-2026)
```

## IEEE Xplore (Command search, with the publication-year filter set to 2017–2026)

```
(("All Metadata":karyotyp* OR "All Metadata":metaphase OR "All Metadata":"chromosome image" OR "All Metadata":"chromosome images" OR "All Metadata":"chromosome classification" OR "All Metadata":"chromosome segmentation" OR "All Metadata":"chromosome detection" OR "All Metadata":"chromosome recognition" OR "All Metadata":"chromosome identification" OR "All Metadata":"chromosome straightening" OR "All Metadata":"chromosome enumeration" OR "All Metadata":"chromosome counting" OR "All Metadata":"chromosome cluster" OR "All Metadata":"overlapping chromosomes" OR "All Metadata":"banded chromosome" OR "All Metadata":"G-banding" OR "All Metadata":"G-banded") AND ("All Metadata":"deep learning" OR "All Metadata":convolutional OR "All Metadata":"neural network" OR "All Metadata":transformer OR "All Metadata":"generative adversarial" OR "All Metadata":"U-Net" OR "All Metadata":YOLO OR "All Metadata":"R-CNN" OR "All Metadata":"artificial intelligence" OR "All Metadata":"domain adaptation" OR "All Metadata":"foundation model" OR "All Metadata":"self-supervised"))
```

## PubMed

```
(karyotyp*[tiab] OR metaphase[tiab] OR "chromosome image"[tiab] OR "chromosome images"[tiab] OR "chromosome classification"[tiab] OR "chromosome segmentation"[tiab] OR "chromosome detection"[tiab] OR "chromosome recognition"[tiab] OR "chromosome identification"[tiab] OR "chromosome straightening"[tiab] OR "chromosome enumeration"[tiab] OR "chromosome counting"[tiab] OR "chromosome cluster"[tiab] OR "chromosome clusters"[tiab] OR "overlapping chromosomes"[tiab] OR "banded chromosome"[tiab] OR "banded chromosomes"[tiab] OR "G-banding"[tiab] OR "G-banded"[tiab]) AND ("deep learning"[tiab] OR convolutional[tiab] OR "neural network"[tiab] OR "neural networks"[tiab] OR transformer[tiab] OR transformers[tiab] OR "generative adversarial"[tiab] OR "U-Net"[tiab] OR YOLO[tiab] OR "R-CNN"[tiab] OR "artificial intelligence"[tiab] OR "domain adaptation"[tiab] OR "foundation model"[tiab] OR "self-supervised"[tiab]) AND 2017:2026[dp]
```

## Other sources

**Citation chasing and preprint servers (October 2026).** Reference lists of the included studies and of the reviews in
Table 1 of the manuscript were screened, and arXiv was checked for recent preprints. This identified 18 reports, and 14 studies were added. Four
were not added: a conference abstract of an included study (`fang2023cancergenet`, of `shamsi2022karyoai`); the
conference paper `xiao2019deepace`, an earlier version of the included journal article `xiao2020deepacev2`; the
meeting abstract `burnside2025gimo`, which the targeted search below showed to be the peripheral-blood arm of a later
journal article (`burnside2026gimo`), so that under the eligibility criteria only the journal article is counted; and
the 2026 meeting abstract `rosenblum2026gimo`, whose results were obtained in December 2026 but which does not
establish that its AI metaphase finder uses deep learning (see the vendor-website note below). Two of the 18 reports
were cited in the draft but recorded only during an internal review of the draft in December 2026: `xiao2019deepace` and
`zhou2024win`, a general medical-imaging paper whose chromosome experiment trains a classifier at one hospital and
tests it at another, which meets the eligibility criteria and was added. The `Route` column of `other_sources.csv` does not separate
citation chasing from preprint servers, because the two were not recorded separately at the time.

## Targeted search (December 2026)

The targeted search covers two topics that the database search covered poorly: clinical evaluations of AI-assisted
karyotyping reported as meeting abstracts, and methods that compare the two homologs of a chromosome pair or detect
anomalies. A first pass, run while the draft was being reviewed, used free-text web queries by language-model
reviewers (Claude, Anthropic) and found six studies (`bechar2023jmb`, `li2024kdd`, `hao2025eaai`, `fedderson2023gimo`,
`hong2023cancergenet` and `borri2023htct`). Because free-text queries cannot be repeated exactly, the search was then
run with the fixed query strings below on 4 December 2026, using two public APIs that need no account. The script
`scripts/targeted_search.py` contains the same strings and repeats the search; `data/targeted_search_records.csv` keeps
the records of the 4 December run.

**S1, meeting-abstract supplements.** Restricted to Genetics in Medicine Open (ISSN 2949-7744; abstracts of the ACMG
meeting and the American Cytogenomics Conference), Cancer Genetics (2210-7762; Cancer Genomics Consortium meeting) and
Hematology, Transfusion and Cell Therapy (2531-1379; Brazilian hematology congress), publication years 2017 to 2026.

OpenAlex (`/works`, filter `title_and_abstract.search`, which stems unquoted words; quoted phrases are matched exactly):

```
primary_location.source.issn:2949-7744|2210-7762|2531-1379, publication_year:2017-2026,
title_and_abstract.search:(karyotype OR karyotyping OR karyogram OR metaphase OR chromosome OR chromosomes OR cytogenetic OR cytogenetics) AND (AI OR "artificial intelligence" OR "deep learning" OR "machine learning" OR "neural network" OR "neural networks")
```

PubMed (E-utilities `esearch`):

```
("Genet Med Open"[ta] OR "Cancer Genet"[ta] OR "Hematol Transfus Cell Ther"[ta]) AND (karyotyp*[tiab] OR karyogram*[tiab] OR metaphase[tiab] OR chromosome*[tiab] OR cytogenetic*[tiab]) AND (AI[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "machine learning"[tiab] OR "neural network"[tiab] OR "neural networks"[tiab]) AND 2017:2026[dp]
```

**S2, homolog comparison and anomaly detection.** All sources, publication years 2017 to 2026. Block A names
chromosomes, block B the comparison of homologs or the detection of anomalies, and block C a learned or data-driven
method.

OpenAlex (`title_and_abstract.search`):

```
(chromosome OR chromosomes OR chromosomal OR karyotype OR karyotyping OR karyogram OR metaphase)
AND (siamese OR homolog OR homologs OR homologue OR homologues OR "homologous chromosome" OR "homologous chromosomes" OR "anomaly detection" OR "abnormality detection" OR "abnormality diagnosis" OR "structural abnormality" OR "structural abnormalities")
AND ("deep learning" OR "neural network" OR "neural networks" OR convolutional OR contrastive OR "metric learning" OR "siamese network" OR "siamese networks" OR "siamese architecture" OR "anomaly detection" OR "artificial intelligence" OR "machine learning" OR "data-driven")
```

PubMed:

```
(chromosome[tiab] OR chromosomes[tiab] OR chromosomal[tiab] OR karyotyp*[tiab] OR karyogram*[tiab] OR metaphase[tiab]) AND (siamese[tiab] OR homolog[tiab] OR homologs[tiab] OR homologue[tiab] OR homologues[tiab] OR "homologous chromosome"[tiab] OR "homologous chromosomes"[tiab] OR "anomaly detection"[tiab] OR "abnormality detection"[tiab] OR "abnormality diagnosis"[tiab] OR "structural abnormality"[tiab] OR "structural abnormalities"[tiab]) AND ("deep learning"[tiab] OR "neural network"[tiab] OR "neural networks"[tiab] OR convolutional[tiab] OR contrastive[tiab] OR "metric learning"[tiab] OR "siamese network"[tiab] OR "siamese networks"[tiab] OR "siamese architecture"[tiab] OR "anomaly detection"[tiab] OR "artificial intelligence"[tiab] OR "machine learning"[tiab] OR "data-driven"[tiab]) AND 2017:2026[dp]
```

**S1b, further meeting-abstract journals (added on 4 December 2026 after an internal review of the draft).** The S1 terms in
seven more journals that publish meeting abstracts on cytogenetics or hematology: Blood (ASH), Clinical Lymphoma
Myeloma & Leukemia (SOHO), HemaSphere (EHA), European Journal of Human Genetics (ESHG), Genetics in Medicine (ACMG),
Journal of Molecular Diagnostics (AMP) and Molecular Cytogenetics.

OpenAlex:

```
primary_location.source.issn:0006-4971|2152-2669|2572-9241|1018-4813|1098-3600|1525-1578|1755-8166,publication_year:2017-2026,title_and_abstract.search:(karyotype OR karyotyping OR karyogram OR metaphase OR chromosome OR chromosomes OR cytogenetic OR cytogenetics) AND (AI OR "artificial intelligence" OR "deep learning" OR "machine learning" OR "neural network" OR "neural networks")
```

PubMed:

```
("Blood"[ta] OR "Clin Lymphoma Myeloma Leuk"[ta] OR "Hemasphere"[ta] OR "Eur J Hum Genet"[ta] OR "Genet Med"[ta] OR "J Mol Diagn"[ta] OR "Mol Cytogenet"[ta]) AND (karyotyp*[tiab] OR karyogram*[tiab] OR metaphase[tiab] OR chromosome*[tiab] OR cytogenetic*[tiab]) AND (AI[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "machine learning"[tiab] OR "neural network"[tiab] OR "neural networks"[tiab]) AND 2017:2026[dp]
```

**Results.** The four queries of S1 and S2 returned 23 (S1, OpenAlex), 1 (S1, PubMed), 793 (S2, OpenAlex) and 47 (S2, PubMed)
records, 825 after records found more than once were merged by DOI or title. The search retrieved all six studies of
the first pass. Fifty records had been handled before: the six studies of the first pass, 35 records of studies already included
from the database search or citation chasing, 8 database records excluded at screening or eligibility, and 1 conference
abstract not added at citation chasing. The other 775 records were screened against the eligibility criteria of the
review (publication from January 2017 to October 2026) in two independent passes by Claude, reading the title, the
abstract, and where needed the publisher's page or full text. The passes agreed on 770 records, and the 5
disagreements were resolved by re-reading the complete abstract. Ten studies were added: six clinical evaluations
(`xu2023gimo`, `steele2025gimo`, `avenarius2025gimo`, `ardila2025cancergenet`, `steele2026gimo`, `burnside2026gimo`) and
four method studies (`kumar2022ssrn`, `kanimozhi2026`, `shivakumar2026ijcisim`, `tabassum2026xai`). The targeted search
therefore added 16 studies. The 765 exclusions are listed with reasons in `targeted_search_records.csv`: 483 did not
analyze human chromosome images, 203 were reviews or other non-research items, 46 analyzed non-human karyotypes, 13
used no deep learning or did not state it, 11 were conference abstracts without results of a clinical evaluation, 3
addressed other cytogenetic assays, 3 were published after the review window, 2 were earlier abstracts of
`burnside2026gimo`, and 1 reported no quantitative results.

S1b returned 265 (OpenAlex) and 13 (PubMed) records. After merging with the earlier records, it added 263 records:
4 had been handled before and 259 were new. Both independent passes excluded all 259 (246 did not analyze human
chromosome images, 11 were reviews or other non-research items, and 2 were versions of included studies), so S1b added
no study. Over S1, S1b and S2, the targeted search returned 1,088 records: the 6 studies of the first pass, 48 records
handled earlier, and 1,034 new records, of which 1,024 were excluded and 10 added.

While these records were screened, one journal article on the vendor's list of clinical studies was also checked
(`dawson2026genes`, an evaluation of an AI-assisted metaphase finder). It was not added, because its full text does not
state that the finder uses deep learning, and the vendor's webinar questions and answers describe its 10x metaphase
finder as not based on a deep neural network. For the same reason `rosenblum2026gimo`, an earlier meeting abstract on
that finder, is not counted.

The two topics of the targeted search were searched more thoroughly than the rest of the field, as Sect. 3.3 of the
review notes. OpenAlex and PubMed are updated continuously, so a later run can return records added after 4 December
2026.

In total, other sources gave 30 studies (14 from citation chasing and preprint servers and 16 from the targeted
search), and the review includes 222 studies; `other_sources.csv` records the route and status of each.
