"""Audits 51 primary ComplianceIQ anchors plus 20 historical KYC comparators.
Phrase presence/overlap are automated checks only, not semantic/legal validation.
Run from Backend: python tools/audit_anchors.py
"""
from pathlib import Path
from collections import Counter
import json,re,csv
OUT=Path("results"); OUT.mkdir(exist_ok=True)
Q=json.loads(Path("data/eval/questions.json").read_text(encoding="utf-8"))
C=json.loads(Path("data/chunks.json").read_text(encoding="utf-8"))
def norm(s):
 # PDF extraction may place amendment footnote numbers immediately before bracketed words (e.g. 1[proceeds).
 s=re.sub(r"\d+(?=\[)", "", str(s).lower())
 return re.sub(r"[^a-z0-9]+","",s)
def words(s): return re.findall(r"[A-Za-z0-9]+",str(s).lower())
def overlap(q,a):
 stop={"what","which","when","who","how","under","the","a","an","of","for","to","is","are","must","may","does","do","pmla","dpdp","act","directions"}
 x={w for w in words(q) if w not in stop}; y={w for w in words(a) if w not in stop}
 return round(len(x&y)/max(1,len(x)),3)
by={}
for c in C: by.setdefault(norm(c.get("source",c.get("regulation_id",""))),[]).append(c)
# Never let the generic historical label satisfy a current-edition KYC lookup.
# The 2016 and 2025 KYC directions are separate instruments. Current KYC is
# eligible only when a chunk carries an explicit 2025 Commercial Banks label.
alias={
 "pmla_2002":["pmla2002"],
 "dpdp_2023":["dpdp2023"],
 "rbi_kyc_2016":["rbikycmasterdirection"],
 "rbi_kyc_2025":[
  "rbicommercialbanksknowyourcustomerdirections2025",
  "rbikycdirections2025commercialbanks",
  "rbikycc2025",
 ]
}
rows=[]
def check(q,role,a,rid):
 if not a:return
 cand=[c for k in alias.get(rid,[norm(rid)]) for c in by.get(k,[])]
 hits=[c for c in cand if norm(a) in norm(c.get("text",""))]
 wc=len(words(a)); ov=overlap(q["question"],a)
 if not cand: status="MISSING_SOURCE_CORPUS"
 elif not hits: status="ANCHOR_NOT_FOUND"
 elif rid.startswith("rbi_kyc_"): status="VERSION_AMBIGUOUS_MATCH" if wc>=8 and ov>=.15 else "VERSION_AMBIGUOUS_REVIEW"
 elif wc<8: status="SHORT_ANCHOR_REVIEW"
 elif ov<.15: status="LOW_QUESTION_OVERLAP_REVIEW"
 else: status="EXACT_MATCH_HEURISTIC_PASS"
 rows.append({"id":q["id"],"family":q["family"],"question":q["question"],"anchor_role":role,"expected_regulation_id":rid,"anchor":a,"word_count":wc,"normalized_exact_match":bool(hits),"matching_chunks":len(hits),"question_anchor_overlap_heuristic":ov,"automated_status":status,"source_labels":"; ".join(sorted({str(h.get("source","")) for h in hits})),"chunk_sections":"; ".join(str(h.get("section","")) for h in hits[:5]),"matched_context_excerpt":" | ".join(str(h.get("text","")).replace("\n"," ")[:500] for h in hits[:2]),"human_semantic_validation":"NOT_PERFORMED","version_provenance":"AMBIGUOUS: generic KYC source label" if rid.startswith("rbi_kyc_") else "source-label match only"})
for q in Q:
 f=q.get("family")
 if f in ("pmla","dpdp"):
  for a in q.get("anchors",[]): check(q,"direct",a,q.get("expected_current_id") or ("pmla_2002" if f=="pmla" else "dpdp_2023"))
 elif f=="kyc":
  for a in q.get("anchors_superseded",[]): check(q,"superseded",a,"rbi_kyc_2016")
  for a in q.get("anchors_current",[]): check(q,"current",a,"rbi_kyc_2025")
fields=list(rows[0]) if rows else []
with (OUT/"anchor_audit.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
summary={"total_anchor_records":len(rows),"primary_questions":sum(q.get("family") in ("kyc","pmla","dpdp") for q in Q),"status_counts":dict(Counter(r["automated_status"] for r in rows)),"exact_match_records":sum(r["normalized_exact_match"] for r in rows),"human_semantic_validation":"NOT PERFORMED","interpretation":"Phrase presence/overlap only. Current-edition KYC anchors require an explicit 2025 Commercial Banks source label; generic historical KYC labels are excluded and reported as missing source corpus."}
(OUT/"anchor_audit.json").write_text(json.dumps({"summary":summary,"records":rows},indent=2,ensure_ascii=False),encoding="utf-8")
print(json.dumps(summary,indent=2))
