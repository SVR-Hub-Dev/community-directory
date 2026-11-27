# Community Directory Data Governance and Verification Plan

Snowy Valleys Resilience Hub Incorporated

Version 0.1 — canonical draft for committee consideration, 27 November 2026.

Document ID: GOV-001. Status: not adopted. Approvals: none recorded.

Start with the [handbook index](../README.md) and [responsibilities](responsibilities.md). The [reconciliation decision](../decisions/0002-governance-reconciliation.md) records how earlier drafts were combined. Completed evidence and sign-offs belong in the private records system described in [approval records](approval-records.md).

The spreadsheet is a proof of concept. The proposed web application extends that work under the auspices of Snowy Valleys Resilience Hub Incorporated, referred to here as the Hub. The Hub should establish responsibility for the data, its transfer from the original project, and each public edition before operating the service.

The objective is a database of real community organisations, services, and facilities with evidence supporting their details and documented authority for collecting, holding, and publishing information. Every public field must pass separate accuracy and publication checks. Unknown information stays unknown; consent does not establish accuracy, and accuracy does not establish permission.

This plan provides operational controls, not a legal opinion or a guarantee of error-free data. A qualified Australian lawyer should determine the Hub's applicable obligations and review the proposed notices, permissions, and hosting arrangements. The review questions below make that work specific. Review legal settings again before launch and when the project's activities change.

## 1 Establish responsibility and legal scope

The committee should approve the directory's purpose, scope, account ownership, and delegated authority. Confirm the Hub's legal name and registration details for notices and agreements. Record whether it operates the directory itself or shares responsibilities with another organisation. Auspicing the project must translate into an agreement about who controls records, handles complaints, pays costs, and authorises publication.

| Responsibility | Accountable person or body | Required evidence |
| --- | --- | --- |
| Purpose, policies, resources, and risk decisions | Hub committee | Resolution and periodic review |
| Lawful data handling and complaints | Appointed Data Custodian, with a deputy | Role description and monitored contact channel |
| Accuracy and sources | Directory coordinator and trained verifiers | Verification records and review queue |
| Public editions | Delegated publisher | Signed release record |
| Access, backups, hosting, and incident containment | Technical administrator | Access register and operational records |
| Applicable law and disputed legal questions | Qualified adviser engaged by the Hub | Written advice and actions register |

People may hold multiple roles in a small project. A second person must approve personal contact publication and safety-related claims. The Publisher and Data Custodian must be different people for edition sign-off. Community group listings additionally need an authorised office-bearer's agreement under project policy. A private individual's home address is excluded, including where a business is based there; use a general locality or approved public business premises instead. Contributors must declare conflicts when reviewing their own organisation's listing.

Commission a focused legal applicability assessment covering:

- Whether the Commonwealth Privacy Act and Australian Privacy Principles apply, considering the Hub's turnover, activities, health services, contracts, related entities, and any existing opt-in. Incorporation and not-for-profit status do not settle this. [OAIC guidance for not-for-profits](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/privacy-for-not-for-profits,-including-charities).
- Whether NSW or Victorian health privacy rules apply to the actual activities and information held. A listing for a health provider is different from a record identifying a person's health needs. Assess jurisdiction and exemptions rather than assuming every cross-border listing triggers both regimes. [NSW HRIP guidance](https://www.ipc.nsw.gov.au/privacy/nsw-privacy-laws/hrip), [Victorian Health Records Act guidance](https://www.health.vic.gov.au/legislation/Health-records-act).
- Transfer permissions, confidentiality, intellectual property, grant conditions, and any partner agreements associated with the original spreadsheet and consultation work.
- Privacy claims outside APP coverage, including the statutory tort for serious invasions of privacy, which has broader application than APP obligations. [OAIC explanation of the tort](https://www.oaic.gov.au/privacy/your-privacy-rights/more-privacy-rights/statutory-tort-for-serious-invasions-of-privacy).
- Defamation, misleading representations, emergency information, contributor terms, and insurance relevant to the service. Where consumer law applies, service claims must have a sound factual basis. [ACCC guidance on misleading claims](https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims).

Use the APPs as the project's minimum policy baseline even if an exemption applies. This policy choice does not amount to formally opting into the Privacy Act; any opt-in needs a separate informed committee decision. The APPs address collection, notice, use, disclosure, quality, security, access, and correction. [OAIC APP quick reference](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference).

## 2 Define what information belongs in the directory

Approve a field inventory before importing real data into a hosted environment. For each field record its purpose, source, classification, authorised users, public channels, and retention rule.

| Information | Treatment |
| --- | --- |
| Organisation name, public service description, role email, switchboard, public premises | Collect only what the directory needs; verify and record the publication basis |
| Named contact, direct mobile, personal email | Treat as personal information; prefer a role contact; obtain explicit, recorded publication permission under Hub policy |
| Private home address, including a home-based business | Exclude the address; use a general locality or approved public business premises |
| Verification correspondence, permission evidence, correction submitter details | Restricted editorial records; minimise contents and access |
| Household plans, vulnerability lists, diagnoses, disability details, children's details, private refuge locations | Exclude from this directory; offer blank planning worksheets for private completion |
| Photographs, descriptive text, logos, maps, and source compilations | Review copyright, licences, confidentiality, and attribution separately |

A business contact can also be personal information, especially for sole traders and volunteers. Do not infer that a named volunteer's mobile is available for unrestricted use. Do not infer an individual's religion, health, or other sensitive attributes from an association with a listed organisation.

Public availability is not blanket permission to collect or reuse personal information. Collection must itself be lawful; keeping data private does not cure an unlawful collection. The OAIC also emphasises collecting only what is reasonably necessary. [OAIC APP 3 collection guidance](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-3-app-3-collection-of-solicited-personal-information).

The operational directory must contain real records. Keep public demonstration and automated test databases separate and clearly labelled as fictional. Real records may be used for authorised private acceptance testing after the handling assessment; never mix invented listings into the operational database or seed real personal contacts into the public repository.

## 3 Review the proof of concept before migration

Treat the workbook as a collection of source assertions to investigate. Existing publication, an “Applied” correction, or a draft label does not establish current accuracy or permission for the new Hub service.

1. Restrict access to the original workbook, PDF, and related correspondence. Inventory existing copies, recipients, and any previous public exposure. Preserve only material justified by the handling and retention assessment.
2. Agree with the original project custodian what the Hub may receive, for what purpose, and under which existing permissions. Determine whether people must be told about the new operator or asked for new permission.
3. Create a staging reconciliation of the workbook's **215 named listing rows** and **27 corrections register records**. Record sheet and row references, import batch, and file checksum. Reconcile every row to a real entity, branch, proposed duplicate, or documented exclusion.
4. Flag missing fields, contradictory contacts, unsupported claims, and ambiguous consent values. The `HIGH` value in the regional sheet is not proof of consent. Missing permission remains unknown.
5. Review duplicates manually. An organisation serving several localities may need one identity with multiple locality links; branches with different services may remain separate. A repeated name alone does not prove duplication.
6. Retain original wording only where necessary as restricted source evidence; create verified current fields separately. An unverified claim can be recorded as “source X stated Y on date Z”, without being promoted to a confirmed fact.
7. Rehearse migration privately and check reconciliation. Do not upload the whole source workbook to a public preview or assume a private Git repository resolves data handling obligations.

Import permission, source accuracy, and publication permission must be established separately. If the transfer basis is unresolved, defer that subset of the import while other verified records progress.

## 4 Verify every publishable fact

Create a verification work item for each listing and reference section. Check entity identity, current operation, service description, public contact details, locality, hours, and any accessibility or preparedness claim. An ABN or incorporated association record can help confirm identity but does not prove current hours, service delivery, or an emergency role. Some genuine informal groups will have no ABN.

Use this evidence hierarchy:

1. Current authoritative registers or agency sources for official status and designations.
2. Direct confirmation from an independently authenticated organisation representative or the person whose contact will be published.
3. The organisation's current official website or maintained public notice for ordinary public service details.
4. Community reports, social media posts, and inherited spreadsheet notes as leads requiring corroboration.

Independently authenticate a person requesting changes through an established organisational channel; a reply to an unverified submission is insufficient. Use proportionate checks rather than routinely collecting identity documents. Obtain confirmation through ordinary administrative channels, never by making test calls to emergency or crisis lines.

Record evidence at field or claim level, or as a clearly identified group of fields checked together. An entry-wide “verified” flag must not conceal an unchecked emergency claim.

| Verification record | Contents |
| --- | --- |
| Subject | Listing ID, revision, and specific fields or claim |
| Evidence | Source identity or URL, source date if known, access date, and minimal supporting extract or correspondence reference |
| Method | Official register, direct confirmation, site review, or other documented method |
| Decision | Confirmed, conflicting, unverified, obsolete, or rejected; with reason |
| Accountability | Verifier, independent reviewer where required, verification date, next review date |

Retain evidence lawfully and proportionately; a full copied website or mailbox is usually unnecessary. Resolve conflicting sources with the responsible organisation or authority. If unresolved, omit the disputed field or hold the listing. Store an unknown phone or opening time as an empty field, never an invented value or guessed number.

AI tools may suggest formatting or possible duplicates for human review. They must not invent contacts, complete gaps as facts, or act as the evidence for a claim. Do not upload restricted source records to an AI service without an approved handling assessment.

For emergency designations, refuge status, radio instructions, and facility capabilities, require an authoritative source and second-person review. Owner confirmation that a building has a battery does not establish that it is an evacuation centre or available to the public during an incident. Where a role depends on activation, express that condition accurately. Keep the directory distinct from a live emergency alert service.

## 5 Establish permission and explain publication

Record a specific basis for holding and publishing each relevant field. For ordinary organisational facts, this may be an approved source and documented editorial decision. For personal contacts, require explicit opt-in under Hub policy. A representative's authority to confirm an organisation's listing does not automatically authorise publishing another individual's personal details.

Provide a concise collection notice explaining the Hub's identity, purposes, information collected, relevant recipients and overseas handling, access and correction process, and complaint contact. Make the full privacy policy available. A notice informs people; it does not by itself obtain consent or make an otherwise unlawful practice lawful.

The permission record should capture:

- The person's identity or the representative's role and verified authority.
- The exact fields and listing revision shown to them.
- Separate choices for website publication and printed or downloadable PDF editions; omission of a personal contact must remain an option.
- The notice and wording version, date, method, and recorded affirmative response.
- Duration or review trigger, limitations, withdrawal instructions, and any later changes.

Explain that website details may be indexed by search engines and that PDFs can be downloaded, printed, and redistributed beyond the Hub's control. Explain what withdrawal can stop and why existing printed or downloaded copies cannot be recalled. Consent should be informed, voluntary, current, specific, and given by someone with capacity. [OAIC consent guidance](https://www.oaic.gov.au/privacy/your-privacy-rights/your-personal-information/consent-to-the-handling-of-personal-information).

Silence is not approval. Send at most a modest, agreed number of follow-ups; if no answer arrives, omit personal fields. A listing can proceed with verified public organisational details when the documented publication basis permits this. Keep verification outreach separate from marketing; assess any commercial messaging against applicable spam rules rather than assuming all not-for-profit messages are exempt. [ACMA spam guidance](https://www.acma.gov.au/avoid-sending-spam).

Approve rights to copied descriptions, images, and source material. Permission to publish in the directory is separate from permission to release material under an open data licence. An open-source code licence must explicitly exclude live data and third-party assets unless separately licensed. [Attorney-General's copyright guidance](https://www.ag.gov.au/rights-and-protections/copyright/copyright-users).

Agree the treatment of inherited RediCommunities material with the relevant rights holders. Describe historical involvement accurately without implying current endorsement. Do not inherit permission to use Red Cross branding from the spreadsheet project; the emblem has specific legal protection. [Australian Red Cross emblem guidance](https://www.redcross.org.au/about/the-red-cross-emblem/guide-to-emblem-use/).

## 6 Make approval enforceable in the application

Maintain separate states for verification, permission, rights clearance, editorial approval, and publication. Each decision applies to a revision and specified fields. A material edit invalidates the relevant prior approvals and returns the changed content to review. Automatically normalising whitespace must not silently alter meaning.

The publication service must reject a field unless:

1. It is an allowed public field backed by adequate current evidence.
2. Collection and publication have a recorded basis covering the intended channel.
3. Required permission is current and has not been withdrawn.
4. Content rights and any required second review are complete.
5. No unresolved dispute, suppression instruction, or overdue critical review blocks it.

Apply the same rule to web pages, search indexes, APIs, profiles, reference tables, CSV exports, and PDFs. Create public snapshots from an explicit field allowlist rather than serialising editorial database rows. Database constraints and server checks should prevent direct clients from bypassing the approval workflow.

Store private evidence, internal notes, and submitter details separately from public fields. Enforce directory-specific access with Supabase policies and server authorisation, use named accounts and MFA for privileged roles, and log approvals and changes. Remove access when a volunteer leaves.

Use Hub-controlled hosting accounts or a documented transfer arrangement from the developer's accounts. Record Supabase, Netlify, email, build, monitoring, backup, and AI providers in a service register. Assess storage regions, support access, subprocessors, contracts, and deletion arrangements. An Australian database region alone does not establish that every data flow stays in Australia. Offshore cloud handling requires a fact-specific use/disclosure assessment where APP 8 applies. [OAIC cross-border guidance](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information).

Keep real data out of public build logs, issue reports, test fixtures, and unauthorised deployment previews. Protect previews with access control; `noindex` is not access control. Encrypt backups, restrict restore access, and rehearse recovery. Apply withdrawals and corrections before a restored copy can become public.

## 7 Publish an accountable edition

Before each release, the publisher reviews a report of additions, changes, removals, verification ages, permission coverage, rights issues, and unresolved disputes. Release a verified subset when appropriate rather than inventing missing information or describing an incomplete directory as comprehensive.

Freeze the approved public snapshot with its edition ID, creation date, record revisions, and content hash. Keep a private approval manifest linking it to the supporting decisions. Generate the website and PDF from that same snapshot, and check every repeated contact and reference section against it.

Two people sign the first edition and every edition containing changed safety-related or personal contact information. Record the approvers and date. Label the publication date and verification dates meaningfully; importing or deploying a record must not reset its verification date. Disclaimers explain scope and limitations but cannot replace evidence, permission, or careful publication.

Test anonymous and editor access, including direct API requests, other-directory access, private columns, file URLs, previous editions, search files, and the print route. A single unauthorised disclosure blocks release until corrected. Verify that withdrawing a record removes it from every maintained public output, not just its detail page.

## 8 Maintain accuracy and handle corrections

The following are proposed operating targets, not statutory deadlines. The Hub must resource them and publish realistic monitoring hours.

| Activity | Initial policy |
| --- | --- |
| Emergency contacts and official facility designations | Recheck before each PDF edition, at least every 90 days, and before the applicable fire season; respond immediately to authoritative change notices |
| Named contacts, hours, and changing service availability | Review at least every six months and on staff or service changes |
| Organisation identity and relatively stable descriptions | Annual review and event-driven updates |
| Personal publication permission | Reconfirm when the person, purpose, fields, or publication scope changes; review annually |
| Plausible privacy or safety complaint | Triage on receipt during monitored hours; restrict disputed material promptly while investigating |
| Routine correction | Acknowledge within two business days; aim to resolve within ten business days or explain the delay |

At a review deadline, automatically flag the item and block it from a new edition until reviewed. Critical safety claims and expired personal permissions must also be suppressed from maintained online outputs when their review or permission lapses. For ordinary overdue facts, the coordinator decides whether to retain a dated label briefly or temporarily remove them under a documented policy.

Give every listing and PDF a correction contact or link. Allow a person to seek correction or removal without creating an account. Authenticate the request proportionately, collect only what is needed, and keep complaint details private. Record the decision, revised evidence, and response; escalate legal disputes to the Data Custodian and adviser.

For withdrawal or a serious error, stop new distribution, regenerate affected pages and search indexes, replace or remove affected PDF downloads, and revoke accessible historical copies the Hub controls. Check caches, storage URLs, previews, and rollback deployments. Mark withdrawn editions in a minimal register without repeating the problematic data, and notify known distributors when warranted. Request removal of cached third-party copies where appropriate; do not promise universal deletion of material already distributed.

An exposed private record is also a potential incident. Contain it, preserve proportionate investigation evidence, assess affected people and harm, and obtain advice on notification duties. Where the NDB scheme applies, eligible breaches require notification to the OAIC and affected individuals; other contractual or legal duties may also apply. [OAIC NDB guidance](https://www.oaic.gov.au/privacy/notifiable-data-breaches/about-the-notifiable-data-breaches-scheme).

Approve a retention schedule before collection: minimise unsuccessful submissions, retain permission evidence only as justified by the publication and legal needs, and place justified historical evidence in restricted storage. Set actual retention and backup expiry periods after legal review. Include exceptions for legal holds, and ensure restored backups do not republish removed information. Do not promise a blanket right to erase records that the Hub must lawfully retain.

## 9 Deliver the plan in manageable stages

| Stage | Actions and deliverables | Completion condition |
| --- | --- | --- |
| Establishment | Committee resolution, named Data Custodian, legal applicability assessment, transfer agreement, field inventory, privacy impact assessment, provider assessment | Authority and handling arrangements settled before further hosted processing of real data |
| Source audit | Private reconciliation, duplicate decisions, 215-row work queue, corrections mapping, risk classification | Every source item accounted for; unresolved assertions clearly separated |
| Verification pilot | Check 15–20 varied listings plus representative emergency tables; trial notices and permission recording | Independent reviewer can reconstruct each publication decision |
| Full verification | Check remaining records, resolve conflicts, record permissions, approve reusable policies | All intended public fields satisfy the checks; excluded items documented |
| Technical acceptance | Approval enforcement, access tests, edition comparison, correction and withdrawal drill, backup restoration drill | No known release-blocking failure remains |
| Launch and upkeep | Signed release, monitored correction channel, review calendar, committee reporting | Named people and funded time support ongoing operations |

Allow approximately two weeks to establish the framework and pilot, subject to legal review availability. As an initial staffing estimate, 15–30 minutes per listing across 215 rows is about **54–108 hours** of checking, before follow-ups, permissions, reference tables, and disputed cases. Measure the pilot and revise the estimate. Launch dates should follow evidence and responses rather than determine which facts are accepted.

The release checklist is:

- Every public organisation or facility has an evidenced identity; every factual public field has an appropriate verification record.
- Every personal field has the required documented permission, and every published asset has a recorded rights basis.
- All safety-related claims have current authoritative evidence and independent review.
- No private household data, unresolved dispute, fictional listing, or unapproved field appears in public outputs.
- The same approved revisions appear in the website and PDF, including reference tables and index content.
- Privacy notices, complaint handling, retention, provider arrangements, and legal assessment are approved and in use.
- Access and withdrawal tests pass, including old downloads and restored backups.
- The publisher and Data Custodian sign the release manifest.

Report quarterly to the committee on overdue reviews, unresolved corrections, missing permissions, access changes, incidents, and withdrawn editions. Review the policy annually and before adding new data types, another directory operator, bulk exports, advertising, or new hosting providers.

This canonical draft supersedes the earlier data governance and integrity plans once adopted. Until adoption it is the implementation design baseline, not an assertion of committee approval. Public consultation editions pass the same accuracy, permission, and safety checks as final editions. Unverified material remains in restricted review. Refer to the [launch checklist](../../planning/go-live-checklist.md) and [roadmap](../../planning/roadmap.md) for implementation work.
