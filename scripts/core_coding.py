"""Summarize the manual full-text codes of the core method studies (the included studies discussed in Sects. 6-12).

data/core_studies_manual.csv holds one row per core study:
  id                    study ID in data/included_studies.csv (database record ID, or the citation key for studies
                        from other sources)
  key, year, task_category
  data_source           C = clinical/private data only, P = public data only, B = both, U = not reported or synthetic
  external_validation   E = a model was tested, without training or adaptation on target data, on data from an
                            institution, centre or banding method that contributed no training data
                        A = tested on another institution or banding method only after training or adapting the model
                            with data from that target (fine-tuning, unsupervised or source-free adaptation,
                            federated training that includes the site)
                        N = internal, temporal (same institution) or no external test
  split_unit            patient, image, chromosome, not reported, or not applicable (no model trained by the authors)
  patients_reported, image_or_case_metric, abnormal_cases, code_released, data_released   Y or N
                        (reporting checklist items, coded from the full text where it was available)
  access                full text or abstract only (what the codes were based on)

Usage: python scripts/core_coding.py [out_dir]          (default out_dir: results_rerun)
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "results_rerun")
OUT.mkdir(parents=True, exist_ok=True)
P = ["2017–2020", "2021–2023", "2024–2026"]
ITEMS = ["patients_reported", "image_or_case_metric", "abnormal_cases", "code_released", "data_released"]
studies = []
for r in csv.DictReader(open("data/core_studies_manual.csv", encoding="utf-8")):
    y = int(r["year"])
    s = {"id": r["id"], "key": r["key"], "year": y, "task": r["task_category"],
         "period": P[0] if y <= 2020 else P[1] if y <= 2023 else P[2],
         "data": r["data_source"], "external": r["external_validation"], "split_unit": r["split_unit"],
         "access": r["access"]}
    for it in ITEMS:
        s[it] = r[it]
    studies.append(s)
per = Counter(s["period"] for s in studies)
summ = {
    "n_core": len(studies),
    "period_n": {p: per[p] for p in P},
    "data": dict(Counter(s["data"] for s in studies)),
    "data_by_period": {p: dict(Counter(s["data"] for s in studies if s["period"] == p)) for p in P},
    "external": dict(Counter(s["external"] for s in studies)),
    "external_by_period": {p: {c: sum(1 for s in studies if s["period"] == p and s["external"] == c)
                               for c in ("E", "A", "N")} for p in P},
    "external_keys": {c: [s["key"] for s in studies if s["external"] == c] for c in ("E", "A")},
    "split_unit": dict(Counter(s["split_unit"] for s in studies)),
    "patient_split_of_trained": [sum(1 for s in studies if s["split_unit"] == "patient"),
                                 sum(1 for s in studies if s["split_unit"] != "not applicable")],
    "checklist": {it: sum(1 for s in studies if s[it] == "Y") for it in ITEMS},
    "checklist_by_period": {p: {it: sum(1 for s in studies if s["period"] == p and s[it] == "Y") for it in ITEMS}
                            for p in P},
    "access": dict(Counter(s["access"] for s in studies)),
}
(OUT / "core_summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "core_coded.json").write_text(json.dumps(studies, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summ, ensure_ascii=False, indent=1))
