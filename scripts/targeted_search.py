"""Targeted search with fixed query strings (December 2026).

The targeted search covers two topics that the database search covered poorly: clinical evaluations of AI-assisted
karyotyping reported as meeting abstracts, and methods that compare the two homologs of a chromosome pair or detect
anomalies. A first pass in December 2026 used free-text web queries. This script re-runs it with the fixed query
strings below, against two public bibliographic APIs that need no account (OpenAlex and PubMed E-utilities), so that
anyone can repeat it. The strings are also listed in data/search_strategy.md.

Each hit is matched by DOI, or else by normalized title, against the records already handled by the review:
data/included_studies.csv (213 included studies), data/screening_records.csv (476 screened database records), and
data/other_sources.csv. Hits that match none of them are marked "new" and were screened against the eligibility
criteria of the review; each was screened in two independent passes, and the decisions (decision, screening stage,
reason, and whether the two passes agreed or were adjudicated) are kept in data/targeted_search_decisions.csv and merged here.

Usage (from the repository root):
    python scripts/targeted_search.py            # run the searches and write data/targeted_search_records.csv
    python scripts/targeted_search.py --offline  # re-match the saved hits (data/targeted_search_records.csv) only
    python scripts/targeted_search.py --queries S1b  # run only the listed searches and add their hits to the saved file

OpenAlex and PubMed are updated continuously, so a later run can return records added after the run date given in
data/search_strategy.md. The saved file keeps the hits of that run.
"""
import csv
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
OUT = D / "targeted_search_records.csv"
DEC = D / "targeted_search_decisions.csv"
UA = {"User-Agent": "karyotyping-dl-review targeted search (https://github.com/chihenkuo/karyotyping-dl-review)"}

# ---- fixed query strings -------------------------------------------------------------------------------------------
# S1: meeting-abstract supplements. Restricted to three journals that publish the abstracts of cytogenetics and
# hematology meetings: Genetics in Medicine Open (ACMG meeting), Cancer Genetics (Cancer Genomics Consortium meeting)
# and Hematology, Transfusion and Cell Therapy (Brazilian hematology congress).
S1_TERMS = ('(karyotype OR karyotyping OR karyogram OR metaphase OR chromosome OR chromosomes OR cytogenetic OR '
            'cytogenetics) AND (AI OR "artificial intelligence" OR "deep learning" OR "machine learning" OR '
            '"neural network" OR "neural networks")')
S1_OPENALEX = ("primary_location.source.issn:2949-7744|2210-7762|2531-1379,publication_year:2017-2026,"
               "title_and_abstract.search:" + S1_TERMS)
S1_PUBMED = ('("Genet Med Open"[ta] OR "Cancer Genet"[ta] OR "Hematol Transfus Cell Ther"[ta]) AND '
             '(karyotyp*[tiab] OR karyogram*[tiab] OR metaphase[tiab] OR chromosome*[tiab] OR cytogenetic*[tiab]) AND '
             '(AI[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "machine learning"[tiab] OR '
             '"neural network"[tiab] OR "neural networks"[tiab]) AND 2017:2026[dp]')
# S2: homolog comparison and anomaly detection, all sources. Block A names chromosomes, block B the comparison of
# homologs or the detection of anomalies, block C a learned or data-driven method.
S2_A = '(chromosome OR chromosomes OR chromosomal OR karyotype OR karyotyping OR karyogram OR metaphase)'
S2_B = ('(siamese OR homolog OR homologs OR homologue OR homologues OR "homologous chromosome" OR '
        '"homologous chromosomes" OR "anomaly detection" OR "abnormality detection" OR "abnormality diagnosis" OR '
        '"structural abnormality" OR "structural abnormalities")')
S2_C = ('("deep learning" OR "neural network" OR "neural networks" OR convolutional OR contrastive OR '
        '"metric learning" OR "siamese network" OR "siamese networks" OR "siamese architecture" OR '
        '"anomaly detection" OR "artificial intelligence" OR "machine learning" OR "data-driven")')
S2_OPENALEX = "publication_year:2017-2026,title_and_abstract.search:" + S2_A + " AND " + S2_B + " AND " + S2_C
S2_PUBMED = ('(chromosome[tiab] OR chromosomes[tiab] OR chromosomal[tiab] OR karyotyp*[tiab] OR karyogram*[tiab] OR '
             'metaphase[tiab]) AND (siamese[tiab] OR homolog[tiab] OR homologs[tiab] OR homologue[tiab] OR '
             'homologues[tiab] OR "homologous chromosome"[tiab] OR "homologous chromosomes"[tiab] OR '
             '"anomaly detection"[tiab] OR "abnormality detection"[tiab] OR "abnormality diagnosis"[tiab] OR '
             '"structural abnormality"[tiab] OR "structural abnormalities"[tiab]) AND ("deep learning"[tiab] OR '
             '"neural network"[tiab] OR "neural networks"[tiab] OR convolutional[tiab] OR contrastive[tiab] OR '
             '"metric learning"[tiab] OR "siamese network"[tiab] OR "siamese networks"[tiab] OR '
             '"siamese architecture"[tiab] OR "anomaly detection"[tiab] OR "artificial intelligence"[tiab] OR '
             '"machine learning"[tiab] OR "data-driven"[tiab]) AND 2017:2026[dp]')
# S1b (added on 4 December 2026 after an internal review of the draft): the same terms in seven further journals that publish
# meeting abstracts on cytogenetics or hematology: Blood (ASH), Clinical Lymphoma Myeloma & Leukemia (SOHO),
# HemaSphere (EHA), European Journal of Human Genetics (ESHG), Genetics in Medicine (ACMG), Journal of Molecular
# Diagnostics (AMP) and Molecular Cytogenetics.
S1B_OPENALEX = ("primary_location.source.issn:0006-4971|2152-2669|2572-9241|1018-4813|1098-3600|1525-1578|1755-8166,"
                "publication_year:2017-2026,title_and_abstract.search:" + S1_TERMS)
S1B_PUBMED = ('("Blood"[ta] OR "Clin Lymphoma Myeloma Leuk"[ta] OR "Hemasphere"[ta] OR "Eur J Hum Genet"[ta] OR '
              '"Genet Med"[ta] OR "J Mol Diagn"[ta] OR "Mol Cytogenet"[ta]) AND (karyotyp*[tiab] OR karyogram*[tiab] OR '
              'metaphase[tiab] OR chromosome*[tiab] OR cytogenetic*[tiab]) AND (AI[tiab] OR "artificial intelligence"[tiab] '
              'OR "deep learning"[tiab] OR "machine learning"[tiab] OR "neural network"[tiab] OR "neural networks"[tiab]) '
              'AND 2017:2026[dp]')
QUERIES = [("S1", "OpenAlex", S1_OPENALEX), ("S1", "PubMed", S1_PUBMED),
           ("S2", "OpenAlex", S2_OPENALEX), ("S2", "PubMed", S2_PUBMED),
           ("S1b", "OpenAlex", S1B_OPENALEX), ("S1b", "PubMed", S1B_PUBMED)]
FIELDS = ["record", "search", "sources", "openalex_id", "pmid", "doi", "year", "publication_date", "title", "venue",
          "type", "match", "decision", "stage", "reason", "agreement"]


def get_json(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return json.load(r)
        except Exception as e:  # transient network or rate-limit error
            if attempt == 3:
                sys.exit("request failed: %s; %s" % (e, url[:300]))
            time.sleep(5 * (attempt + 1))


def openalex(flt):
    # Plain page numbers (not cursor paging), which OpenAlex serves without an API key up to 10,000 results;
    # searches with many boolean operators are limited to one request per second.
    out, page = [], 1
    sel = "id,doi,display_name,publication_year,publication_date,type,primary_location"
    while page:
        time.sleep(1.5)
        q = urllib.parse.urlencode({"filter": flt, "per-page": 200, "page": page, "select": sel})
        r = get_json("https://api.openalex.org/works?" + q)
        for w in r["results"]:
            src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
            out.append({"openalex_id": w["id"].rsplit("/", 1)[-1], "doi": norm_doi(w.get("doi")),
                        "year": w.get("publication_year") or "", "publication_date": w.get("publication_date") or "",
                        "title": w.get("display_name") or "", "venue": src, "type": w.get("type") or ""})
        page = page + 1 if len(out) < r["meta"]["count"] and r["results"] else None
    return out


def pubmed(term):
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    r = get_json(base + "esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": term, "retmode": "json",
                                                                  "retmax": 10000}))
    ids, out = r["esearchresult"]["idlist"], []
    for i in range(0, len(ids), 200):
        s = get_json(base + "esummary.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids[i:i + 200]),
                                                                       "retmode": "json"}))["result"]
        for pmid in ids[i:i + 200]:
            x = s[pmid]
            doi = next((a["value"] for a in x.get("articleids", []) if a["idtype"] == "doi"), "")
            out.append({"pmid": pmid, "doi": norm_doi(doi), "year": (x.get("pubdate") or "")[:4],
                        "publication_date": x.get("sortpubdate", "")[:10].replace("/", "-"),
                        "title": x.get("title") or "", "venue": x.get("fulljournalname") or x.get("source") or "",
                        "type": "; ".join(x.get("pubtype", []))})
        time.sleep(0.4)
    return out


def norm_doi(d):
    d = (d or "").strip().lower()
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", d)


def norm_title(t):
    t = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def known_records():
    """DOI and title index of every record the review already handled."""
    by_doi, by_title = {}, {}

    def add(doi, title, label):
        if norm_doi(doi):
            by_doi.setdefault(norm_doi(doi), label)
        if len(norm_title(title)) > 20:
            by_title.setdefault(norm_title(title), label)
    for r in csv.DictReader(open(D / "included_studies.csv", encoding="utf-8")):
        add(r["doi"], r["title"], "included study " + r["id"])
    for r in csv.DictReader(open(D / "other_sources.csv", encoding="utf-8")):
        add(r["DOI"], r["Title"], "other source " + r["Key"] + " (" + r["Status"].split(":")[0] + ")")
    for r in csv.DictReader(open(D / "screening_records.csv", encoding="utf-8-sig")):
        add(r["DOI"], r["Title"], "database record " + r["RID"] + " (" + r["Final status"] + ")")
    return by_doi, by_title


def merge(hits, rows=None):
    """One row per record across searches and sources (matched by DOI, else by title)."""
    rows = rows or []
    idx = {(("doi", r["doi"]) if r.get("doi") else ("t", norm_title(r["title"]))): i for i, r in enumerate(rows)}
    for search, source, h in hits:
        k = ("doi", h["doi"]) if h.get("doi") else ("t", norm_title(h["title"]))
        if k not in idx:
            idx[k] = len(rows)
            rows.append({f: "" for f in FIELDS} | {kk: v for kk, v in h.items() if kk in FIELDS})
        r = rows[idx[k]]
        for f in ("openalex_id", "pmid", "doi", "venue", "publication_date"):
            r[f] = r[f] or h.get(f, "")
        r["search"] = "; ".join(sorted(set(filter(None, r["search"].split("; ") + [search]))))
        r["sources"] = "; ".join(sorted(set(filter(None, r["sources"].split("; ") + [source]))))
    return rows


def main():
    if "--offline" in sys.argv:
        rows = [{f: r.get(f, "") for f in FIELDS} for r in csv.DictReader(open(OUT, encoding="utf-8"))]
    else:
        only = sys.argv[sys.argv.index("--queries") + 1].split(",") if "--queries" in sys.argv else None
        seed = None
        if only:
            seed = [{f: r.get(f, "") for f in FIELDS} for r in csv.DictReader(open(OUT, encoding="utf-8"))]
        hits = []
        for search, source, q in QUERIES:
            if only and search not in only:
                continue
            got = openalex(q) if source == "OpenAlex" else pubmed(q)
            print(search, source, len(got), "hits")
            hits += [(search, source, h) for h in got]
        rows = merge(hits, seed)
    by_doi, by_title = known_records()
    dec = {}
    if DEC.exists():
        dec = {r["record"]: r for r in csv.DictReader(open(DEC, encoding="utf-8"))}
    rows.sort(key=lambda r: (r["search"], r["title"].lower()))
    for n, r in enumerate(rows, 1):
        r["record"] = r["openalex_id"] or ("PMID" + r["pmid"])
        # A record with a screening decision was new on the run date, even if it has since been included.
        r["match"] = "new" if r["record"] in dec else (by_doi.get(r["doi"]) or by_title.get(norm_title(r["title"])) or "new")
        d = dec.get(r["record"], {})
        new = r["match"] == "new"
        r["decision"] = d.get("decision", "") if new else "already handled"
        for f in ("stage", "reason", "agreement"):
            r[f] = d.get(f, "") if new else ""
    tmp = OUT.with_suffix(".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    tmp.replace(OUT)
    from collections import Counter
    print(len(rows), "unique records;", Counter(r["decision"] or "not screened" for r in rows))


if __name__ == "__main__":
    main()
