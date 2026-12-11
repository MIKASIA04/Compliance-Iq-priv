# Manuscript v12 consistency and bibliography audit

**Audit date:** 11 December 2026  
**Artifact inspected:** `ComplianceIQ_Implementation_Paper_Anonymous_Dec11_2026_v12.docx` and its LibreOffice PDF render.  
**Scope:** structural bibliography/citation consistency and document layout only. This is not a publisher-source verification of every reference.

## Results

| Check | Result |
|---|---:|
| Numbered bibliography entries | 32 |
| Bibliography entries with an in-text numeric citation | 32/32 |
| In-text numeric citation numbers outside the bibliography range | 0 |
| Entries with a DOI string | 23 |
| Entries with a stable URL but no DOI string | 9 |
| PDF page count | 13 |
| PDF page size | A4 |

References 8 and 12 are proceedings papers with publisher/proceedings URLs rather than DOI strings. Government/regulatory instruments and vendor product pages also appropriately use official URLs rather than DOI identifiers. The presence of a DOI or URL is a structural check only; it does not prove that the DOI resolves to the stated title, or that every venue, volume, issue, page range, article number, instrument number, amendment date and effective date is correct.

## Corrections to stale status notes

Earlier status text in this repository refers to a 26-entry, 12-page manuscript. That description is stale for v12. The inspected v12 copy contains **32 references**, all 32 have at least one numeric in-text citation, and the rendered PDF is **13 A4 pages**. Update reviewer response notes and submission checklists to use these v12 counts.

## Reviewer-comment implications

- **R2-8 (references cited):** structural citation coverage is complete in v12: 32/32 bibliography entries are cited.
- **R2-10 (bibliographic metadata):** remains partly open. A source-by-source publisher/official-record check of every metadata field is still required; this audit does not close it.
- **E3 (reference verification):** remains partly open for the same reason.
- **E7 (layout):** v12 is confirmed as 13 A4 pages. It remains necessary to check the actual target publisher template and its page limit.
- **E5 / R1j / R2-4:** automated checks do not replace final human copyediting and author approval.

## Evidence boundary

The document was read from the generated DOCX and its rendered PDF in the working session. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifact, or frontend asset was accessed or changed. No live Flat-vs-Graph evaluation was run. The author-supplied 51-question results remain reported with their provenance and limitations; they were not independently reproduced by this audit.


## Publisher/institutional metadata spot-check — 11 December 2026

A source-level check was started against publisher/institutional records for the numbered scholarly references. The following entries have direct corroboration in this pass:

| Ref. | Checked fields | Finding |
|---|---|---|
| 1 | Title, author list, journal, volume, pages, DOI | Matches institutional repository and PubMed metadata: *Information Systems*, vol. 54, pp. 209–234 (2015), DOI 10.1016/j.is.2015.02.007. PubMed spells the first author's full name Linh Thao Ly; the manuscript's initials L.T. are consistent. |
| 2 | Title, journal, volume, pages, DOI, year | Matches available bibliographic metadata: *Future Generation Computer Systems*, vol. 159, pp. 161–171 (2024), DOI 10.1016/j.future.2024.05.027. |

Sources for this spot-check:
- Institutional record for ref. 1: https://bia.unibz.it/esploro/outputs/journalArticle/Compliance-monitoring-in-business-processes-Functionalities/991005964844801241
- PubMed record for ref. 1: https://pubmed.ncbi.nlm.nih.gov/26635430/
- Bibliographic record for ref. 2: https://app.cochat.ai/papers/10.1016/j.future.2024.05.027

**Scope limitation:** this pass verifies only refs. 1–2. It does not close the source-by-source audit for refs. 3–32. Ref. 2's cited record is an aggregated bibliographic source rather than the publisher landing page, so the final publisher-level check is still recommended. Keep R2-10/E3 partly open until the remaining entries are checked against publisher or official records.


## Publisher metadata audit — additional verified entries — 11 December 2026

The following bibliography entries were checked against publisher or institutional repository records in addition to refs. 1–2:

| Ref. | Verified metadata | Result |
|---|---|---|
| 3 | Jullum et al.; *Journal of Money Laundering Control*, vol. 23, issue 1, 15 Jan 2020, pp. 173–186; DOI 10.1108/JMLC-07-2019-0055 | Matches publisher-hosted article record. |
| 6 | Cheng, Zou, Xiang and Jiang; *Frontiers of Computer Science*, vol. 19, issue 9, article 199609 (2025); DOI 10.1007/s11704-024-40474-y | Matches journal/publisher page. |
| 9 | Černevičienė and Kabašinskas; *Artificial Intelligence Review*, vol. 57, article 216 (2024); DOI 10.1007/s10462-024-10854-8 | Matches Springer publisher page; institutional repository also reports issue 8 and pages 1–45. Article number 216 is the publisher's canonical locator. |
| 10 | Martins, de Almeida, Cardoso and Nunes; *IEEE Access*, vol. 12, pp. 618–629; DOI 10.1109/ACCESS.2023.3347028; online publication 25 Dec 2023/current version 3 Jan 2024 | Matches IEEE Xplore and ISCTE-IUL institutional repository. The manuscript's 2024 volume citation is appropriate; optionally state online publication date only if needed. |

Sources:
- Ref. 3 publisher record: https://www.sciencedirect.com/org/science/article/pii/S1368520120000643
- Ref. 6 journal page: https://journal.hep.com.cn/fcs/EN/10.1007/s11704-024-40474-y
- Ref. 9 Springer page: https://link.springer.com/article/10.1007/s10462-024-10854-8
- Ref. 9 institutional metadata: https://epubl.ktu.edu/object/elaba%3A205775352/index.html
- Ref. 10 IEEE Xplore: https://ieeexplore.ieee.org/document/10373833/
- Ref. 10 institutional repository: https://repositorio.iscte.pt/entities/publication/b11916b4-1a56-4b31-adba-18c36bb4362d/full

### Tally

Refs. **1, 2, 3, 6, 9 and 10** now have recorded metadata checks (6/32). Ref. 2 still merits a final direct publisher-page check; its record in the first pass was an aggregated bibliographic source. This audit does not close R2-10/E3. References 4–5, 7–8 and 11–32 remain to be individually checked.


## Publisher/proceedings metadata audit — refs. 4, 5, 7 and 8 — 11 December 2026

| Ref. | Verified metadata | Result |
|---|---|---|
| 4 | Weber, Domeniconi, Chen, Weidele, Bellei, Robinson and Leiserson; title; arXiv:1908.02591; 31 July 2019; DOI 10.48550/arXiv.1908.02591 | Matches the arXiv record. It is a workshop/tutorial preprint and dataset paper; retain the arXiv citation rather than imply a journal publication. |
| 5 | Cheng, Ye, Xiang, Ma, Zhang and Jiang; *IEEE Transactions on Knowledge and Data Engineering*, vol. 35, issue 12, pp. 12444–12457 (2023); DOI 10.1109/TKDE.2023.3272396 | Matches the University of Technology Sydney institutional repository and DBLP record. |
| 7 | Ribeiro, Singh and Guestrin; KDD '16, 22nd ACM SIGKDD Conference, pp. 1135–1144 (2016); DOI 10.1145/2939672.2939778 | Matches conference metadata and DBLP. |
| 8 | Lundberg and Lee; *Advances in Neural Information Processing Systems*, vol. 30 (NIPS 2017); official NeurIPS proceedings record | Matches the official NeurIPS paper record. The manuscript's citation is adequate; no page range is shown on the official landing page, so do not invent one. |

Sources:
- Ref. 4 arXiv: https://arxiv.org/abs/1908.02591
- Ref. 5 University of Technology Sydney repository: https://opus.lib.uts.edu.au/handle/10453/175688
- Ref. 5 DBLP: https://dblp.org/rec/journals/tkde/ChengYXMZJ23.html
- Ref. 7 proceedings metadata: https://www.scienceopen.com/document?vid=6af721b2-9a79-498f-a94f-b42b0788a5fb
- Ref. 7 DBLP: https://dblp.org/rec/conf/kdd/Ribeiro0G16.html
- Ref. 8 official NeurIPS proceedings: https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html

### Updated tally

References **1, 2, 3, 4, 5, 6, 7, 8, 9 and 10** now have metadata checks recorded (10/32). Ref. 2's check still relies on an aggregated bibliographic record and needs direct publisher confirmation. Refs. 11–32 remain to be individually checked. These checks are evidence of bibliographic consistency, not a blanket guarantee that every field in all references is complete.


## Publisher metadata audit — refs. 11–17 — 11 December 2026

The following entries were checked against publisher or official proceedings records:

| Ref. | Verified metadata | Result |
|---|---|---|
| 11 | Cynthia Rudin; *Nature Machine Intelligence*, vol. 1, issue 5, pp. 206–215 (2019); DOI 10.1038/s42256-019-0048-x | Matches Nature publisher page and PubMed. |
| 12 | Patrick Lewis et al.; NeurIPS 2020, *Advances in Neural Information Processing Systems*, vol. 33, pp. 9459–9474; official proceedings landing page | Matches NeurIPS proceedings. The manuscript's abbreviated author list is acceptable if consistently styled; the full record lists 12 authors. |
| 13 | Abdelrahman Abdallah, Bhawna Piryani and Adam Jatowt; *Journal of Big Data*, vol. 10, article 127 (2023); DOI 10.1186/s40537-023-00802-8 | Matches Springer publisher page and Crossmark. Article number 127 is the canonical locator; no page range should be added. |
| 14 | Ilias Chalkidis et al.; ACL 2022, *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics*, vol. 1, pp. 4310–4330; DOI 10.18653/v1/2022.acl-long.297 | Matches ACL Anthology official record. |
| 15 | Neel Guha et al.; NeurIPS 2023 Datasets and Benchmarks Track, *Advances in Neural Information Processing Systems* 36, pp. 44123–44279; DOI 10.52202/075280-1915 | Matches official NeurIPS proceedings and proceedings publisher record. The complete author list is substantially longer than the abbreviated “et al.” form; acceptable if the target style permits. |
| 16 | Hudson de Martim; JURIX 2025, *Legal Knowledge and Information Systems*, Frontiers in Artificial Intelligence and Applications, vol. 416, pp. 282–287 (2025); DOI 10.3233/FAIA251598 | Matches IOS Press/SAGE publisher record and proceedings front matter. Correct title is “An Ontology-Driven Graph RAG for Legal Norms: A Hierarchical, Temporal, and Deterministic Approach”; the manuscript's title is shortened and should be replaced with the full publisher title for exactness. |
| 17 | Douglas W. Arner, Jànos Barberis and Ross P. Buckley; *Northwestern Journal of International Law & Business*, vol. 37, issue 3, pp. 371–414 (2017) | Matches Northwestern's official journal issue and article record. The manuscript's author initials and page range are consistent. |

Sources:
- Ref. 11 Nature: https://www.nature.com/articles/s42256-019-0048-x
- Ref. 11 PubMed: https://pubmed.ncbi.nlm.nih.gov/35603010/
- Ref. 12 NeurIPS proceedings: https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html
- Ref. 13 Springer: https://link.springer.com/article/10.1186/s40537-023-00802-8
- Ref. 13 Crossmark: https://crossmark.crossref.org/dialog/?doi=10.1186%2Fs40537-023-00802-8
- Ref. 14 ACL Anthology: https://aclanthology.org/2022.acl-long.297/
- Ref. 15 NeurIPS: https://proceedings.neurips.cc/paper_files/paper/2023/hash/89e44582fd28ddfea1ea4dcb0ebbf4b0-Abstract-Datasets_and_Benchmarks.html
- Ref. 15 proceedings publisher: https://www.proceedings.com/075280-1915.html
- Ref. 16 publisher: https://journals.sagepub.com/doi/10.3233/FAIA251598
- Ref. 16 volume front matter: https://journals.sagepub.com/doi/pdf/10.3233/FAIA416_fm
- Ref. 17 Northwestern official issue: https://scholarlycommons.law.northwestern.edu/njilb/vol37/iss3/
- Ref. 17 Northwestern article: https://scholarlycommons.law.northwestern.edu/njilb/vol37/iss3/2/

### Tally and required manuscript correction

Refs. **1–17** now have source checks recorded, except ref. 2 still needs direct publisher confirmation (the earlier check used an aggregated bibliographic source). Ref. 16 should be corrected to the full publisher title in the manuscript. This audit does not close R2-10/E3 until refs. 18–32 are checked and the title correction is incorporated in the manuscript.


## Regulatory and vendor reference audit — refs. 18–32 — 11 December 2026

The following records were checked against official RBI, India Code, Gazette/MeitY or vendor sources. The checks establish source identity and key metadata; they do not substitute for a legal analysis of every provision cited in the manuscript.

| Ref. | Record | Result / action |
|---|---|---|
| 18 | RBI KYC Master Direction 2016, id=11566; repeal notice RBI/2025-26/101, 28 Nov 2025 | The historical instrument and repeal notice are correctly identified. Retain only as historical comparator; do not imply it is the current Commercial Banks KYC instrument. |
| 19 | RBI Commercial Banks KYC Directions 2025, RBI/DOR/2025-26/169, 28 Nov 2025 | Official source identity and issue date confirmed. Current consolidated page date and amendment history are addressed in the separate v14 source correction record. |
| 20 | Prevention of Money-laundering Act, 2002, Act 15 of 2003 | India Code record should be treated as the official legislation source. The citation correctly distinguishes the Act's short title/year from its Act number/year. |
| 21 | RBI Guidelines on Digital Lending, RBI/2022-23/111, 2 Sep 2022 | Historical/repealed guidance. Keep the explicit “repealed” label and pair with the 2025 Directions where current digital-lending requirements are discussed. |
| 22 | RBI Digital Lending Directions 2025, RBI/2025-26/36, 8 May 2025 | Official RBI Master Directions record confirms title, identifier and date. |
| 23 | RBI Fraud Risk Management Directions 2024, RBI/DOS/2024-25/118, 15 Jul 2024 | Official RBI notification confirms title, identifier, date and original scope. These directions were superseded/repealed for commercial banks by the 2026 Directions; use as historical source only where the manuscript's analysis is explicitly time-bounded to 2024. |
| 24 | Digital Personal Data Protection Act, 2023, Act 22 of 2023 | India Code legislation citation is consistent with the Act title and Act number. |
| 25 | DPDP Rules 2025, G.S.R. 846(E), 13 Nov 2025, read with corrigendum G.S.R. 892(E), 10 Dec 2025 | MeitY/Gazette source chain is cited. The corrigendum is separately identified; preserve the distinction between notification and correction. |
| 26 | RBI Commercial Banks Fraud Risk Management Directions 2026, RBI/DoS/2026-27/412, 31 Jul 2026 | Official RBI notification confirms title, identifier, date and immediate commencement. It expressly repeals earlier fraud-risk instructions applicable to Commercial Banks; reference 23 must not be presented as current. |
| 27–29 | NICE Actimize, SAS AML, Fenergo AML transaction monitoring | Official vendor product pages support the descriptive feature statements. These are vendor-authored materials, not independent product evaluations; the manuscript correctly avoids performance ranking. |
| 30 | Gazette notification G.S.R. 843(E), 13 Nov 2025 (DPDP Act commencement) | Citation identifies the commencement notification separately from the Act and Rules. Maintain the phased commencement distinction; do not imply every substantive Act provision commenced on 13 Nov 2025. |
| 31 | RBI Commercial Banks KYC Second Amendment Directions 2026, RBI/2026-27/311, 27 Nov 2026 | Official RBI circular identifies the instrument and date. The SOP commencement is 1 July 2027 or an earlier date selected by a bank; describe this as a future/conditional commencement, not universally operational now. |
| 32 | RBI Commercial Banks KYC Amendment Directions 2026, RBI/2026-27/257, 18 Sep 2026 | Official RBI notification identifies the amendment; certified-copy facility extension to FPIs and immediate commencement are stated in the source. |

Official-source records used:
- Ref. 18 historical RBI KYC page: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11566
- Ref. 18 repeal notice: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13171
- Ref. 19 current Commercial Banks KYC page: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- Ref. 20 India Code: https://www.indiacode.nic.in/bitstream/123456789/15402/1/moneylaunderingact2002.pdf
- Ref. 21 RBI 2022 digital lending guidelines: https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12382
- Ref. 22 RBI 2025 Digital Lending Directions: https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12848
- Ref. 23 RBI 2024 fraud directions: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12702&Mode=0
- Ref. 24 India Code DPDP Act: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf
- Ref. 25 MeitY DPDP Rules and corrigendum: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa
- Ref. 26 RBI 2026 fraud directions: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13641
- Ref. 27 NICE Actimize: https://www.niceactimize.com/anti-money-laundering
- Ref. 28 SAS AML: https://www.sas.com/en_in/software/anti-money-laundering.html
- Ref. 29 Fenergo: https://www.fenergo.com/transaction-monitoring
- Ref. 30 Gazette commencement notification: https://egazette.gov.in/WriteReadData/2025/267647.pdf
- Ref. 31 RBI KYC Second Amendment: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx?Id=13763
- Ref. 32 RBI KYC Amendment: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0

### Bibliography status after this pass

All 32 bibliography entries now have a source identity/metadata review recorded, but **not all 32 have equally strong publisher-level metadata corroboration**. Refs. 1–17 were checked as described above; ref. 2 still needs a direct publisher landing-page confirmation. Refs. 18–26 and 30–32 were checked against official legislation/regulator sources. Refs. 27–29 are vendor-authored product descriptions. Therefore R2-10/E3 can be upgraded from “not yet audited” to **partly verified; final DOI/venue/page-field sweep and ref. 2 publisher confirmation pending**, but should not be called fully closed.

### Required exact-title correction

Ref. 16 in the manuscript v14 shortened the publisher's article title. The full title is “An Ontology-Driven Graph RAG for Legal Norms: A Hierarchical, Temporal, and Deterministic Approach.” The working manuscript v15 corrects this exact title. The v15 DOCX is supplied separately in the conversation; it is not yet publisher-template certified.


## Official regulatory-source audit — refs. 18–24 — 11 December 2026

| Ref. | Official-source finding | Bibliographic assessment |
|---|---|---|
| 18 | RBI's official 2016 KYC page confirms original issue date 25 February 2016 and consolidation updated 14 August 2025. RBI circular RBI/2025-26/101 dated 28 November 2025 expressly repealed the 2016 Master Direction with immediate effect in the specified payment-system context and directed those references to the 2025 Commercial Banks KYC Directions. | The citation correctly identifies the historical instrument and update date, but its status must be explicit: superseded/repealed; it is not the current Commercial Banks KYC instrument. Retain it only when discussing historical corpus/version drift. |
| 19 | RBI's official Commercial Banks KYC page confirms RBI/DOR/2025-26/169, dated 28 November 2025, updated as on 27 November 2026. | Current consolidated-page date is correct in v14/v15. The amendment instruments and their distinct effective dates must be separately identified; 27 November 2026 Second Amendment is not universally effective before 1 July 2027 unless a bank adopts it earlier. |
| 20 | India Code official PMLA PDF is cited by title and Act number. | The bibliographic identity is consistent; the PDF itself should be treated as the base Act, not a fully consolidated amendment text. For operative provisions, cite the specific amendment/updated official text where required. |
| 21 | RBI's official page for Guidelines on Digital Lending states that the 2022 circular has been repealed and directs readers to the 8 May 2025 Digital Lending Directions. | The entry's “(repealed)” qualifier is essential and correct. It is historical only. |
| 22 | RBI's official 8 May 2025 notification confirms title, reference number RBI/2025-26/36 and commencement: immediate except paragraph 6 from 1 November 2025 and paragraph 17 from 15 June 2025. | Bibliographic identity and staged commencement are confirmed. |
| 23 | RBI's official Master Directions page confirms title, RBI/DOS/2024-25/118, DOS.CO.FMG.SEC.No.5/23.04.001/2024-25 and date 15 July 2024; it specifies applicability to commercial banks (including RRBs) and AIFIs. | Bibliographic identity is confirmed. Keep the applicability limitation; do not generalise this instrument to all regulated entities. |
| 24 | India Code official PDF identifies the Digital Personal Data Protection Act, 2023, Act No. 22 of 2023. | Basic identity is confirmed. The Act's provisions have phased commencement under the 13 November 2025 notification; cite that commencement notification where describing operative duties. |

Official sources:
- Ref. 18, RBI 2016 KYC page: https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11566
- Ref. 18, RBI repeal circular RBI/2025-26/101: https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=13171
- Ref. 19, RBI Commercial Banks KYC 2025 page: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141
- Ref. 20, India Code PMLA PDF: https://www.indiacode.nic.in/bitstream/123456789/15402/1/moneylaunderingact2002.pdf
- Ref. 21, RBI 2022 Digital Lending Guidelines (repealed): https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12382
- Ref. 22, RBI Digital Lending Directions 2025: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12848&Mode=0
- Ref. 23, RBI Fraud Risk Management Directions 2024: https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=12702
- Ref. 24, India Code DPDP Act PDF: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf

### Important legal-version note

For references 18, 20 and 24, a citation to the base Act/Direction alone does not establish the complete operative law at the manuscript's stated date. For the PMLA and DPDP provisions, use the amended/commenced provision text relevant to the specific claim. For the historical 2016 KYC entry, explicitly describe it as superseded, not current. The 2025 Digital Lending Directions supersede the 2022 Guidelines.

### Tally

Refs. **1–24** now have a source check recorded, with ref. 2 still awaiting a direct publisher landing-page check. References 25–32 remain. The checks for 18–24 verify official source identity/scope/status, not every claim in the manuscript that may cite those instruments.


## Official-source and vendor-page audit — refs. 25–32 — 11 December 2026

| Ref. | Verified source details | Assessment / caveat |
|---|---|---|
| 25 | MeitY/Gazette G.S.R. 846(E), 13 November 2025, Digital Personal Data Protection Rules, 2025. Rules 1, 2 and 17–21 commenced on publication; Rule 4 after one year; Rules 3, 5–16, 22 and 23 after eighteen months. MeitY's official documents page separately lists the corrigendum G.S.R. 892(E). | Base citation is correct. Corrigendum notification is dated 10 December 2025; Gazette publication record is dated 11 December 2025. The bibliography's “10 December 2025” should be understood as the notification date, not Gazette publication date. It is clearer to write “notification dated 10 December 2025 (Gazette published 11 December 2025)” if space permits. |
| 26 | RBI official notification confirms title, RBI/DoS/2026-27/412, DoS.CO.FMG.6/23.04.001/2026-27, 31 July 2026; Directions apply to Commercial Banks and exclude SFBs, Payments Banks and LABs. | Metadata and scope confirmed. The Directions came into effect immediately upon issuance. |
| 27 | NICE Actimize official AML overview describes entity-centric AML, AI/machine learning, KYC, suspicious activity monitoring, sanctions screening and reporting. | Vendor product-page title and claims broadly match. Cite as vendor-authored product description, not independent performance evidence. |
| 28 | SAS official India AML product page describes end-to-end data integration, entity resolution, automated monitoring, AI/ML, investigation management, reporting and decision transparency. | Vendor product-page title and capabilities match. Avoid implying an independent benchmark or guaranteed uplift. |
| 29 | Fenergo official AML Transaction Monitoring page describes hybrid detection, continuous transaction monitoring, client/KYC context, alert management and investigation/case management. | Vendor product-page title and claims broadly match. Claims are vendor-authored. |
| 30 | Gazette G.S.R. 843(E), dated 13 November 2025, appoints phased commencement under DPDP Act 2023: specified provisions commence on publication, section 6(9) and section 27(1)(d) after one year, and the listed main operational provisions after eighteen months. | Metadata and phased commencement verified against the Gazette PDF. Use the notification when stating whether a specific DPDP duty was in force at the manuscript's reference date. |
| 31 | RBI official circular index and press release confirm Commercial Banks KYC Second Amendment Directions, 2026, RBI/2026-27/311, DoR.AML.REC.No.263/14-01-001/2026-27, dated 27 November 2026. RBI press release says the SOP takes effect 1 July 2027 or an earlier date a bank may decide. | Metadata and commencement confirmed. Do not imply universal immediate commencement. |
| 32 | RBI official notification confirms Commercial Banks KYC Amendment Directions, 2026, RBI/2026-27/257, DOR.AML.REC.226/14.01.002/2026-27, dated 18 September 2026; it extends the alternative certified-copy facility to FPIs and takes effect immediately. | Metadata, substantive subject and commencement confirmed. |

Sources:
- Ref. 25 Gazette Rules G.S.R. 846(E): https://egazette.gov.in/WriteReadData/2025/267650.pdf
- Ref. 25 MeitY official Rules/corrigendum listing: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa
- Ref. 25 corrigendum IndiaCode reproduction of Gazette text: https://indiacode.ecourtsindia.com/rules/corrigendum-to-digital-personal-data-protection-rules-2025-d95eb25b/
- Ref. 26 RBI notification: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13641
- Ref. 27 NICE Actimize: https://www.niceactimize.com/anti-money-laundering
- Ref. 28 SAS India: https://www.sas.com/en_in/software/anti-money-laundering.html
- Ref. 29 Fenergo: https://www.fenergo.com/transaction-monitoring
- Ref. 30 Gazette G.S.R. 843(E): https://egazette.gov.in/WriteReadData/2025/267647.pdf
- Ref. 31 RBI circular index: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx?Id=13763
- Ref. 31 RBI press release: https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64062
- Ref. 32 RBI notification: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0

### Final bibliography tally for manuscript v15

A source-level audit record now exists for **all 32 references**. However, not all are equally strong: ref. 2 still lacks a direct publisher landing-page confirmation; refs. 27–29 are vendor-authored product descriptions; and official Acts/Directions establish instrument identity and selected commencement/scope facts but do not automatically verify every legal proposition in the manuscript. The audit therefore records source checks, not a blanket legal opinion or independent validation of every in-text claim.

For the formal reviewer response, R2-10/E3 can be upgraded from “not yet source-checked” to **“bibliography source-check completed with explicit exceptions/limitations”** only after the author accepts the above exceptions and the reference 16 title correction is incorporated in the final manuscript. Ref. 2 should be replaced with or supplemented by the actual publisher landing-page record before claiming fully verified DOI metadata.


## Direct publisher confirmation — reference 2 — 11 December 2026

Reference 2 is now directly confirmed against the Elsevier ScienceDirect article page (the publisher landing page), with the Bournemouth University repository as a corroborating institutional record.

- Exact title: “Transaction monitoring in anti-money laundering: A qualitative analysis and points of view from industry”
- Authors: Berkan Oztas, Deniz Cetinkaya, Festus Adedoyin, Marcin Budka, Gokhan Aksu and Huseyin Dogan
- Journal: *Future Generation Computer Systems*
- Volume 159, October 2024, pages 161–171
- DOI: 10.1016/j.future.2024.05.027
- Publisher page: https://www.sciencedirect.com/science/article/pii/S0167739X24002607
- Institutional record: https://eprints.bournemouth.ac.uk/39895/

This resolves the earlier exception for ref. 2. Together with the checks recorded above, all 32 bibliography entries now have source records, including direct publisher confirmation for refs. 2, 3, 5–17 where applicable; official-government records for regulatory instruments; and vendor-authored product pages for refs. 27–29. For ref. 4 the arXiv record is the primary record; for ref. 8 the official NeurIPS proceedings page is the primary record. This is a completed bibliographic identity/metadata audit with source-type qualifications, not a legal opinion or a guarantee that every legal proposition cited in the body is correct.
