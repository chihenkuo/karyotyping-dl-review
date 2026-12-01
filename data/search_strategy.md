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

Reference lists of the included studies and of the reviews in Table 1 of the manuscript were screened, and arXiv was
checked for recent preprints (16 reports, 14 studies added). In December 2026 a targeted search of the abstract
supplements of genetics and hematology meetings (Genetics in Medicine Open, Cancer Genetics, Hematology, Transfusion and
Cell Therapy) and of methods that compare homologous chromosomes added 7 studies. `other_sources.csv` records the route
for each of the 21 studies.
