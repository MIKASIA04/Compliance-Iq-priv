"""Generate anchor questions and a non-blocking phrase-presence diagnostic report.
A zero exit status means the diagnostic ran; it does not mean all anchors matched or were
semantically/legal validated. See README_ANCHOR_AUDIT.md. Run from Backend."""
import argparse, json, re, sys
from pathlib import Path

parser = argparse.ArgumentParser(description="Generate the offline retrieval question set.")
parser.add_argument("--questions-only", action="store_true", help="Write the question JSON and exit without reading data/chunks.json.")
parser.add_argument("--output", default="data/eval/questions.json", help="Output JSON path (default: data/eval/questions.json).")
args = parser.parse_args()

def norm(s):
    # Remove OCR/PDF footnote markers inserted immediately before bracketed text (e.g. 1[proceeds).
    s = re.sub(r"\d+(?=\[)", "", str(s).lower())
    return re.sub(r"[^a-z0-9]", "", s)

Q = []
def add(qid, family, typ, question, anchors_old=None, anchors_cur=None, anchors=None, cur=None, enabled=True):
    Q.append({"id": qid, "family": family, "type": typ, "question": question,
              "expected_current_id": cur,
              "anchors": anchors or [],                  # direct questions (PMLA / DPDP)
              "anchors_superseded": anchors_old or [],   # text as in the OLD version
              "anchors_current": anchors_cur or [],      # text as in the NEW version (fill from 2025/2026 PDF)
              "enabled": enabled})

# ---- KYC: temporal (indexed 2016 + 2025). anchors_current MUST be filled from the 2025 PDF ----
K = "rbi_kyc_2025"
add("K01","kyc","temporal","What is the Video based Customer Identification Process (V-CIP)?",["video based customer identification process v-cip an alternate method of customer identification"],anchors_cur=["an alternative method by which an authorised official of the bank conducts customer identification with facial recognition"],cur=K)
add("K02","kyc","temporal","Who is the beneficial owner when the customer is a company?",["where the customer is a company the beneficial owner is the natural person"],anchors_cur=["Where the customer is a company, the beneficial owner is the natural person(s), who, whether acting alone or together"],cur=K)
add("K03","kyc","temporal","Who is the beneficial owner when the customer is a partnership firm?",["where the customer is a partnership firm the beneficial owner is the natural person"],anchors_cur=["has / have ownership of / entitlement to more than 10 percent of capital or profits of the partnership"],cur=K)
add("K04","kyc","temporal","Who is the beneficial owner of an unincorporated association or body of individuals?",["where the customer is an unincorporated association or body of individuals the beneficial owner is the natural person"],anchors_cur=["entitlement to more than 15 percent of the property or capital or profits of the unincorporated association"],cur=K)
add("K05","kyc","temporal","What are the requirements for opening accounts of Politically Exposed Persons?",["shall have the option of establishing a relationship with PEPs"],anchors_cur=["shall have the option of establishing a relationship with PEPs"],cur=K)
add("K06","kyc","temporal","What is a Principal Officer under the KYC directions?",["principal officer means an officer at the management level nominated by the RE"],anchors_cur=["means a bank's nominated officer at the management level, responsible for furnishing information as per rule 8 of the Rules"],cur=K)
add("K07","kyc","temporal","Who is a Designated Director under the KYC directions?",["means a person designated by the RE to ensure overall compliance"],anchors_cur=["means a person whom the bank designates to ensure overall compliance with the obligations imposed under chapter IV"],cur=K)
add("K08","kyc","temporal","Can a regulated entity enter into a relationship with a shell bank?",["shall not be entered into or continued with a shell bank"],anchors_cur=["enter into or continue a correspondent relationship with a shell bank"],cur=K)
add("K09","kyc","temporal","How often must KYC be updated for low-risk customers?",["once in every ten years for low-risk customers"],anchors_cur=["once in every eight years for medium risk customers and once in every 10 years for low risk customers"],cur=K)
add("K10","kyc","temporal","What monitoring applies to accounts of marketing firms?",["transactions in accounts of marketing firms"],anchors_cur=["The bank shall closely monitor the transactions in accounts of marketing firms"],cur=K)
add("K11","kyc","temporal","Who are non-face-to-face customers?",["non-face-to-face customers means customers who open accounts without visiting the branch"],anchors_cur=["means customers who open accounts without visiting the branch / offices of the bank or meeting the officials"],cur=K)
add("K12","kyc","temporal","Who is a walk-in customer?",["walk-in customer means a person who does not have an account-based relationship with the RE"],anchors_cur=["means a person who does not have an account based relationship with the bank, but undertakes transactions with the bank"],cur=K)
add("K13","kyc","temporal","When must a Unique Customer Identification Code (UCIC) be allotted?",["a unique customer identification code ucic shall be allotted while entering into new relationships"],anchors_cur=["The bank shall allot Unique Customer Identification Code (UCIC) while entering into new relationships with individual customers"],cur=K)
add("K14","kyc","temporal","What is correspondent banking under the KYC directions?",["correspondent banking is the provision of banking services by one bank"],anchors_cur=["Correspondent banking is the provision of banking services by one bank (the correspondent bank) to another bank"],cur=K)
add("K15","kyc","temporal","What must regulated entities do on receiving an order to freeze assets under Section 12A?",["in case an order to freeze assets under section 12A is received"],anchors_cur=["receives an order to freeze assets under section 12A from the CNO, the bank shall, without delay, take necessary action"],cur=K)
add("K16","kyc","temporal","What are small accounts under the KYC directions?",["small accounts referred to in paragraph 23"],anchors_cur=["small accounts referred to in paragraph 28 of Chapter VI"],cur=K)
add("K17","kyc","temporal","What is a batch transfer in the context of wire transfers?",["batch transfer is a transfer comprised of a number of"],anchors_cur=["batch transfer is a transfer comprised of a number of individual wire transfers"],cur=K)
add("K18","kyc","temporal","What is the Central KYC Records Registry?",["central kyc records registry"],anchors_cur=["means an entity defined under Rule 2(1) of the Rules, to receive, store, safeguard and retrieve the KYC records"],cur=K)
add("K19","kyc","temporal","Who bears responsibility for customer due diligence and enhanced due diligence when third parties are relied on?",["responsibility for customer due diligence and undertaking enhanced due diligence measures as applicable will be with the RE"],anchors_cur=["The bank will have the ultimate responsibility for customer due diligence and undertaking enhanced due diligence measures"],cur=K)
add("K20","kyc","temporal","Which account holders may be subject to periodic KYC updation, and at what frequency for high-risk customers?",["periodic updation"],anchors_cur=["once in every two years for high risk customers, once in every eight years for medium risk customers"],cur=K)

# ---- PMLA (direct) ----
P = "pmla_2002"
add("P01","pmla","direct","What is the offence of money-laundering under PMLA?",anchors=["process or activity connected with the proceeds of crime including its concealment, possession, acquisition or use and projecting or claiming it as untainted property"],cur=P)
add("P02","pmla","direct","What transaction records must a reporting entity maintain under PMLA?",anchors=["maintain a record of all transactions, including information relating to transactions covered under clause (b), in such manner as to enable it to reconstruct individual transactions"],cur=P)
add("P03","pmla","direct","For how long must transaction records be maintained under Section 12 of PMLA?",anchors=["maintained for a period of five years from the date of transaction between a client and the reporting entity"],cur=P)
add("P04","pmla","direct","What presumption applies to proceeds of crime in proceedings under Section 24 of PMLA?",anchors=["in the case of a person charged with the offence of money-laundering under section 3, the Authority or Court shall, unless the contrary is proved, presume that such proceeds of crime are involved in money-laundering"],cur=P)
add("P05","pmla","direct","How is an Adjudicating Authority appointed under PMLA?",anchors=["the Central Government shall, by notification, appoint an Adjudicating Authority"],cur=P)
add("P06","pmla","direct","When may an authority exercise the power of survey under PMLA?",anchors=["where an authority, on the basis of material in his possession, has reason to believe (the reasons for such belief to be recorded in writing) that an offence under section 3 has been committed, he may enter any place"],cur=P)
add("P07","pmla","direct","What may an authorised officer do during a search under PMLA?",anchors=["enter and search any building, place, vessel, vehicle or aircraft where he has reason to suspect that such records or proceeds of crime are kept"],cur=P)
add("P08","pmla","direct","What recorded belief is required before an authorised officer may arrest a person under PMLA?",anchors=["reason to believe (the reason for such belief to be recorded in writing) that any person has been guilty"],cur=P)
add("P09","pmla","direct","What bail restriction applies to a person accused of an offence under PMLA?",anchors=["no person accused of an offence under this Act shall be released on bail or on his own bond unless"],cur=P)
add("P10","pmla","direct","When may persons in charge of a company be deemed guilty of a PMLA contravention?",anchors=["every person who, at the time the contravention was committed, was in charge of, and was responsible to the company"],cur=P)
add("P11","pmla","direct","For how long may the Director provisionally attach property under Section 5 of PMLA?",anchors=["provisionally attach such property for a period not exceeding one hundred and eighty days from the date of the order"],cur=P)
add("P12","pmla","direct","What civil-court powers does the Adjudicating Authority have for summons and evidence under PMLA?",anchors=["the same powers as are vested in a civil court under the Code of Civil Procedure, 1908"],cur=P)
add("P13","pmla","direct","How must a reporting entity verify the identity of its clients under PMLA?",anchors=["Every Reporting Entity shall verify the identity of its clients and the beneficial owner"],cur=P)
add("P14","pmla","direct","What is the general imprisonment range for the offence of money-laundering under PMLA?",anchors=["rigorous imprisonment for a term which shall not be less than three years but which may extend to seven years"],cur=P)
add("P15","pmla","direct","Which courts may be designated as Special Courts under PMLA?",anchors=["designate one or more Courts of Session as Special Court or Special Courts or such area or areas or for such case or class or group of cases as may be specified in the notification"],cur=P)

# ---- DPDP (direct) ----
D = "dpdp_2023"
add("D01","dpdp","direct","What is a Data Fiduciary under the DPDP Act?",anchors=["data fiduciary means any person who alone or in conjunction with other persons determines the purpose and means of processing"],cur=D)
add("D02","dpdp","direct","What is a Data Principal under the DPDP Act?",anchors=["the individual to whom the personal data relates"],cur=D)
add("D03","dpdp","direct","What is personal data under the DPDP Act?",anchors=["personal data means any data about an individual who is identifiable by or in relation to such data"],cur=D)
add("D04","dpdp","direct","Which events fall within the DPDP Act definition of a personal data breach?",anchors=["unauthorised processing of personal data or accidental disclosure, acquisition, sharing, use, alteration, destruction or loss of access"],cur=D)
add("D05","dpdp","direct","What personal-data and purpose information must a consent notice specify?",anchors=["the personal data and the purpose for which the same is proposed to be processed"],cur=D)
add("D06","dpdp","direct","What is one legitimate use of personal data under section 7(a)?",anchors=["for the specified purpose for which the Data Principal has voluntarily provided her personal data"],cur=D)
add("D07","dpdp","direct","Is tracking or targeted advertising directed at children allowed?",anchors=["shall not undertake tracking or behavioural monitoring of children or targeted advertising directed at children"],cur=D)
add("D08","dpdp","direct","Whose consent is needed to process a child's personal data?",anchors=["obtain verifiable consent of the parent of such child or the lawful guardian"],cur=D)
add("D09","dpdp","direct","What functions must a Consent Manager enable for a Data Principal?",anchors=["to give, manage, review and withdraw her consent through an accessible, transparent and interoperable platform"],cur=D)
add("D10","dpdp","direct","What is a Significant Data Fiduciary?",anchors=["significant data fiduciary means any data fiduciary or class of data fiduciaries as may be notified by the central government"],cur=D)
add("D11","dpdp","direct","Who is a Data Protection Officer under the DPDP Act?",anchors=["data protection officer means an individual appointed by the significant data fiduciary"],cur=D)
add("D12","dpdp","direct","Who may a Data Principal nominate to exercise rights after death or incapacity?",anchors=["any other individual, who shall, in the event of death or incapacity of the Data Principal, exercise the rights"],cur=D)
add("D13","dpdp","direct","What is the right to correction and erasure of personal data?",anchors=["right to correction completion updating and erasure of her personal data"],cur=D)
add("D14","dpdp","direct","What security safeguards must a Data Fiduciary take?",anchors=["by taking reasonable security safeguards to prevent personal data breach"],cur=D)
add("D15","dpdp","direct","When does the DPDP Act apply to processing outside India?",anchors=["related to offering of goods or services to Data Principals within the territory of India"],cur=D)
add("D16","dpdp","direct","What is the maximum penalty for failing to take reasonable security safeguards?",anchors=["may extend to two hundred and fifty crore rupees"],cur=D)

# ---- Out of corpus: correct behaviour is to say the excerpts do not contain the answer ----
for i,q in enumerate(["What is the maximum fine under the EU GDPR?",
  "What are the SEBI rules on insider trading?",
  "What is the per-transaction UPI limit set by NPCI?",
  "What is the GST rate on financial services?",
  "What is the minimum capital adequacy ratio under Basel III?",
  "What is the FinCEN suspicious activity report filing threshold in the United States?"],1):
    add(f"O{i:02d}","none","out_of_corpus",q)

# ---- Fraud (second temporal pair): enable once rbi_fraud_2024.pdf / rbi_fraud_2026.pdf are indexed ----
F = "rbi_fraud_2026"
add("F01","fraud","temporal","What is the Central Fraud Registry?",anchors_cur=["web-based searchable database maintained by RBI"],cur=F,enabled=False)
add("F02","fraud","temporal","How much time must a bank give a person to respond to a show cause notice before declaring fraud?",anchors_cur=["reasonable time of not less than 21 days"],cur=F,enabled=False)
add("F03","fraud","temporal","What is the Special Committee of the Board for Monitoring and Follow-up of cases of Frauds?",anchors_cur=["Special Committee of the Board for Monitoring and Follow-up of cases of Frauds"],cur=F,enabled=False)
add("F04","fraud","temporal","What is a Red Flagged Account?",anchors_cur=["Red Flagged Account"],cur=F,enabled=False)
add("F05","fraud","temporal","How often must the Board review the Fraud Risk Management Policy?",anchors_cur=["at least once in three years"],cur=F,enabled=False)
add("F06","fraud","temporal","What is the date of detection to be reported in the Fraud Monitoring Return?",anchors_cur=["to be reported in FMR, is the actual date when the fraud"],cur=F,enabled=False)

output_path = Path(args.output)
output_path.parent.mkdir(parents=True, exist_ok=True)
with output_path.open("w", encoding="utf-8") as output_file:
    json.dump(Q, output_file, indent=2, ensure_ascii=False)
print(len(Q), "questions;", sum(q["enabled"] for q in Q), "enabled")
print(sum(q["family"] != "none" for q in Q), "in-scope questions;", sum(q["family"] == "none" for q in Q), "out-of-corpus questions")
if args.questions_only:
    print("Question-only mode: regulatory corpus was not read.")
    sys.exit(0)

# ---- schema-aware source-presence verification (repository chunks use source/section/status) ----
try:
    chunks = json.load(open("data/chunks.json", encoding="utf-8"))
except FileNotFoundError:
    sys.exit("data/chunks.json not found; run regulation extraction first")

def source_key(c):
    return re.sub(r"[^a-z0-9]+", "", str(c.get("source", c.get("regulation_id", ""))).lower())

by_source = {}
for c in chunks:
    by_source.setdefault(source_key(c), []).append(norm(c.get("text", "")))

source_aliases = {
    "pmla_2002": ["pmla2002"],
    "dpdp_2023": ["dpdp2023"],
    # The legacy checked-in KYC chunks use a generic "Rbi Kyc Master Direction"
    # label and contain the 2016 Master Direction. They must NEVER satisfy a
    # current-version 2025 lookup. Only a separately identified 2025 source
    # label may satisfy this alias list.
    "rbi_kyc_2025": [
        "rbicommercialbankskyc2025",
        "rbicommercialbanksknowyourcustomerdirections2025",
        "rbikycdirections2025commercialbanks",
    ],
    "rbi_kyc_2016": ["rbikycmasterdirection"],
}
bad = 0
def check(qid, label, anchors, rid):
    global bad
    aliases = source_aliases.get(rid, [re.sub(r"[^a-z0-9]+", "", rid.lower())])
    candidates = [t for alias in aliases for t in by_source.get(alias, [])]
    if not candidates:
        print(f"  MISSING SOURCE CORPUS {qid} [{label}]: {rid}"); bad += 1; return
    for a in anchors:
        if not any(norm(a) in t for t in candidates):
            print(f"  NOT FOUND {qid} [{label}] in {rid}: {a}"); bad += 1
for q in Q:
    if q["family"] in ("pmla", "dpdp"):
        check(q["id"], "anchor", q["anchors"], q["expected_current_id"])
    if q["family"] == "kyc":
        check(q["id"], "superseded", q["anchors_superseded"], "rbi_kyc_2016")
        check(q["id"], "current", q["anchors_current"], "rbi_kyc_2025")
print("anchor presence diagnostic:", "all phrases found" if bad == 0 else f"{bad} unmatched phrase(s)")
print("NOTE: this is report-only; a successful run means execution completed, not that anchors passed validation.")
print("NOTE: 2025 KYC anchors are checked only against explicitly versioned Commercial Banks 2025 source labels; generic legacy KYC labels cannot satisfy current-version checks.")
