# Data Integrity and Legal Compliance Plan

Prepared for the Snowy Valleys Resilience Hub Incorporated (SVRH) community directory project, 27 November 2026.
Companion to [PROPOSAL2.md](PROPOSAL2.md).

## Purpose

The web app will extend a proof-of-concept spreadsheet and booklet into a directory run by SVRH. The
directory will be published on the web and in print, and the code will be open source. Two goals apply:

1. **Correct and real.** Every published listing describes an organisation, service or place that exists. Its
   details are current, come from a source we can name, and have been checked within a defined period.
2. **Lawful.** Collecting, storing and publishing the data, and handing it over from the proof of concept,
   complies with Australian law. That covers privacy, copyright, defamation, emergency-information
   liability, protected names and emblems, spam and accessibility.

This plan sets out the governance, processes and app controls that meet both goals. It gives
the project's understanding of the law but **is not legal advice**. Section 2 lists the questions to put to a
lawyer before the first public edition. Free help for incorporated associations is available from
[Justice Connect Not-for-profit Law](https://www.nfplaw.org.au/).

## 1. Starting position: what the proof of concept tells us

The current workbook is a consultation draft. It shouldn't be treated as verified or consented data:

- Many rows carry "Pending community verification" or "verify" in Notes or Hours. Some descriptions are
  generic placeholders (for example "Local business or service in Tumbarumba.").
- Only the regional sheet has a `Consent` column. Its values (`HIGH`, `Pending verification`) don't
  record anyone's permission.
- The Corrections Register says "confirm consent before publication" against applied changes. Applying a
  correction is not the same as getting permission.
- Some listings make claims about businesses, such as "reportedly closed", or about emergency roles, such
  as evacuation centres, safer places and refuges, that are still awaiting confirmation.
- The material was produced through the Australian Red Cross RediCommunities program. The project contact
  is a Red Cross staff member, and the PDF metadata names them as author. The ownership of the workbook and
  booklet design, and the terms on which information was collected, have not been documented for SVRH.

**Consequence:** the import (PROPOSAL2 migration steps 1–6) brings all rows into the database as
*unverified, permission unknown, not publishable*. Each row becomes publishable only after the processes below.

## 2. Phase 0: Legal and governance foundations (before importing live data)

| # | Action | Owner | Output |
|---|---|---|---|
| 0.1 | Committee resolution adopting the directory as an SVRH project, naming a **Data Custodian** (accountable for the data) and a **Publisher** (approves editions). Publisher and Custodian can't be the same person for emergency content. | SVRH committee | Minutes |
| 0.2 | **Written handover agreement with Australian Red Cross** covering: (a) who owns copyright in the workbook, booklet text, layout and photographs; (b) permission for SVRH to use and adapt them, including under an open-source licence for any template material; (c) what collection notices or consents Red Cross gave contributors, and whether that allows disclosure to SVRH; (d) whether Red Cross name, emblem or RediCommunities branding may appear. | Custodian + Red Cross program contact | Signed agreement or letter |
| 0.3 | Get legal advice on the questions in the table below. | Custodian | Advice note filed privately |
| 0.4 | Adopt policies: Privacy Policy, Collection Notice, Listing & Consent Policy, Corrections & Takedown Policy, Emergency Information Policy, Data Breach Response Plan, Records Retention schedule. Drafts are outlined in this document. | Custodian, committee approval | Published policies (privacy and corrections publicly linked from the site and booklet) |
| 0.5 | Confirm **insurance**: public liability, and whether professional indemnity / association liability cover extends to publishing information, including emergency information. | Treasurer | Insurer confirmation |
| 0.6 | Replace the Red Cross project contact in front matter with an SVRH role contact, for example a directory@ address, not a personal email. | Custodian | Updated content block |

**Questions for legal advice**

1. **Privacy Act 1988 (Cth).** Is SVRH an APP entity? Associations under the A$3 million turnover threshold
   are usually exempt. The exemption can be lost by "trading in personal information", meaning disclosing
   it for a benefit, service or advantage. Does publishing a directory, or accepting any funding tied to it,
   affect this? *The plan assumes SVRH will follow the Australian Privacy Principles (APPs) anyway.* It can
   also opt in formally under s 6EA.
2. **Statutory tort for serious invasions of privacy.** Schedule 2 of the Privacy and Other Legislation
   Amendment Act 2024 applies regardless of the small business exemption. Confirm that publishing individuals'
   contact details or locations without consent is avoided by the consent rules below.
3. **Handover of data collected by Red Cross**, which is an APP entity. What does Red Cross need from SVRH,
   and what must SVRH tell contributors, for a lawful transfer? Is re-confirmation from every listed party
   required, or only where personal information is involved?
4. **Defamation** (uniform Defamation Acts, NSW and Vic). Wording rules for adverse statements about
   businesses (closed, unreliable, unverified), and how the corrections process supports a defence.
5. **Liability for emergency information** (negligence; Civil Liability Act 2002 NSW and Wrongs Act 1958 Vic).
   Is the disclaimer wording adequate? What sourcing standard is needed for safer places, refuges, radio
   frequencies and emergency numbers?
6. **Protected names and emblems.** The Red Cross name and emblem are protected under the Geneva Conventions
   Act 1957 (Cth). Confirm what may appear in the booklet, the site and the open-source repository, and
   what acknowledgement wording is allowed.
7. **Copyright** in descriptions, photos and reference lists taken from third-party websites and government
   pages, and the licence for publishing the directory data openly, if that's intended.
8. **Records retention** periods for consent evidence and correction records after a listing is withdrawn.

## 3. Classify every listing before it can be published

Each listing gets an **entity type**. This decides what evidence and permission it needs.

| Entity type | Examples from the workbook | Verification source | Permission rule |
|---|---|---|---|
| **A. Government / statutory** | Police, FRNSW, SES, Council offices, NSW RFS Neighbourhood Safer Places | Official website or published list, captured with URL and date | No consent needed for official public contacts. Must match the official source exactly. |
| **B. Public infrastructure / place** | Paddys River Falls, Sugar Pines, rail trail, rest areas | Land manager (Forestry Corp, NPWS, Council) page | No consent needed. Rewrite descriptions in our own words. |
| **C. Business** | Motels, cafes, wineries, tradespeople | ABN Lookup / business name register, plus the business's own channels, plus direct contact | Business contact details: **notify and give a chance to opt out**, at minimum. **Explicit consent** where the contact is a sole trader's personal mobile, personal email or home address. |
| **D. Community group / association / club** | CWA branch, Men's Shed, sporting clubs, halls | NSW Fair Trading / Consumer Affairs Victoria associations register, ACNC register, plus contact with an office-bearer | **Explicit consent** from an authorised office-bearer. Prefer role-based contacts (secretary@…) over named volunteers. |
| **E. Individual** | Any named private person, or a contact that is only a person | Direct contact | **Explicit written consent required.** Default: don't list individuals. Use the organisation or role instead. |
| **F. Emergency role claim** | "Evacuation centre", "safer place", "refuge", "emergency relief centre", "animal holding" | The agency or Council that designates it, captured with document or URL and date | A role can only be stated if an authoritative source designates it. Community-offered spaces are labelled "community-offered, not an official designation" and need the owner's consent. |

If an entry falls into several types, the strictest rule applies.
**Never publish:** home addresses of individuals, information about vulnerable residents, health
information about any person, or household plans. The private appendix stays a blank template only.

## 4. Verification process (correct and real)

### 4.1 Field-level provenance

Every public field (name, description, phone, email, website, address, hours, category, emergency role) records:
- **source type**: official register, organisation's own website, direct confirmation, community report, or other published source
- **source reference**: URL, document, or "phone call with [role], [date]"
- **verified_at** and **verified_by** (editor)
- **evidence reference**, stored privately (screenshot, email, consent form)

A community report, such as a correction submission or local knowledge, can **start** a verification but
can never **complete** one on its own.

### 4.2 Verification levels

| Level | Meaning | Publishable? |
|---|---|---|
| 0 Unverified | Imported or reported, not checked | No |
| 1 Source-checked | Matches a current independent source (register or official site) | Consultation editions only, labelled "to be confirmed" |
| 2 Confirmed | Confirmed directly by the organisation, or for type A/B by the official source | Yes |
| 3 Confirmed + emergency-reviewed | Level 2, plus a second editor has checked any emergency claim against the designating authority | Required for any type F claim and for the emergency sections |

### 4.3 Checks before saving and before each edition (automated in the app)

- Phone numbers are valid Australian formats, stored as text and shown in a consistent format.
- Email syntax is valid and the domain has mail (MX) records. Websites resolve without errors, and links are
  re-checked before each edition. Broken links are flagged, never silently removed.
- Duplicate detection on normalised name, phone, email and address. This covers known cases such as
  Memorial Hall and the bank entries.
- Optional ABN Lookup (free public web service) for type C/D, to confirm the entity exists and is active.
- Placeholder and boilerplate descriptions are blocked from publication. Text such as
  "Local business or service in …" fails validation.
- Words in hours or notes like "verify", "approx", "pending" or "check locally" block level 2.
- Category and capacity values must come from the controlled lists (PROPOSAL2 normalisation step).

### 4.4 Re-verification cycle

- **Emergency sections and type F claims:** re-verified before every edition **and** before each bush fire
  danger period. In Snowy Valleys this normally starts in spring; confirm the local dates each year.
- **All other listings:** re-verified at least every 12 months. The app shows a "due" queue. A listing more
  than 3 months overdue drops out of the next edition automatically until it's re-verified.
- **Closures:** a report of closure moves the listing to "under review" and hides it from the next edition.
  It does **not** publish "reportedly closed". It's withdrawn once the closure is confirmed.
- Every public listing and the booklet shows "Last confirmed: month year".

## 5. Permission and consent process (lawful)

### 5.1 Collection notice (APP 5)

Every consent request, correction form and verification email includes a short notice. It says:
who SVRH is, what will be published, where (website, printed booklet, PDF download, and open data
export if adopted), why, how long it stays, how to correct or withdraw, and a link to the Privacy Policy.

### 5.2 Consent request

A standard request is sent by email, web form or a printed form at consultation sessions. It shows
**exactly the fields that will appear** and asks the organisation to:
- confirm or correct each field,
- choose channels separately: web, print, open-data export,
- confirm the person is authorised to agree for the organisation.

The app stores the response as a permission record: who, role, date, method, channels, the fields shown, and
an evidence file. For phone or in-person consent, the editor records a note at the time and sends a
confirmation email.

### 5.3 Withdrawal and takedown

- Withdrawal can be requested through the site, by email or by phone, and is acknowledged within 2 business days.
- The listing is removed from the **website within 5 business days** (urgent safety or privacy cases within
  1 business day, using the urgent withdrawal procedure in PROPOSAL2), and is left out of all future editions.
- Already-printed booklets can't be recalled. An errata note goes on the website and in the next edition, and
  the outdated PDF is withdrawn from download.
- Every request and action is logged in the corrections and audit records.

### 5.4 Communications compliance

Verification and consent emails are non-promotional and sent from an SVRH address. They identify SVRH and
include a way to opt out of further contact. This aligns with the Spam Act 2003. The project won't use listing
contacts for newsletters, fundraising or other SVRH purposes unless the person has opted in separately.

## 6. Content rules

- **Original wording.** Descriptions are written by editors or supplied by the listed organisation. Don't
  copy text from third-party websites, tourism sites or review sites. Factual data (names, phone numbers,
  official lists) may be checked against these sources, with the source recorded.
- **Images** are used only with a recorded licence or the owner's written permission. This includes the cover
  photograph.
- **Neutral, factual statements** about organisations. No ratings, opinions, or unconfirmed adverse claims.
- **Emergency language.** Official designations use the designating agency's exact term and cite it.
  Nothing becomes "official" through its category. Every emergency page and the booklet carry the
  approved "always follow official directions / call 000" statement, the edition date, and links to the
  live official sources (NSW RFS, VicEmergency, SES, Council). Static lists that copy an official register,
  such as Neighbourhood Safer Places, say "correct as at [date] — check [official source] for the current list".
- **Branding.** No Red Cross name, emblem or program branding without written authorisation (section 2, item 0.2).
  SVRH branding and acknowledgements use agreed wording.
- **Accessibility.** The website targets WCAG 2.2 AA, which supports obligations under the Disability
  Discrimination Act 1992. Every edition also has an accessible HTML version.

## 7. Security and data handling

- Host the Supabase project in the **Sydney region (ap-southeast-2)**. Private data (permission evidence,
  submitter contacts, notes) stays there and isn't sent offshore (APP 8). Netlify and any CI
  runners only receive the **public snapshot**.
- Keep private fields in separate restricted tables, as in PROPOSAL2 "Publication controls". Public pages,
  search files, PDFs and exports are built only from the approved public snapshot.
- Editors get the least access they need. Use invitation-only accounts, require MFA for Publisher and
  Custodian, and remove access when someone leaves.
- An audit log records every change and approval: who, what, when, and the previous value.
- **Open-source repository:** fictional demo data only. Never commit the real workbook, PDF, exports, `.env`
  files or evidence, including in git history. Automated secret scanning and a pre-commit check guard
  against this.
- **Data Breach Response Plan:** contain, assess, notify affected people, and notify the OAIC if SVRH is
  covered or chooses to follow the Notifiable Data Breaches scheme. Review after each incident.
- Backups are encrypted, kept in private storage in Australia, and restored as a test once per quarter
  (PROPOSAL2 backup section).
- Privacy-respecting analytics only, with no third-party tracking cookies. If none are used, the Privacy
  Policy says so.

## 8. Publication gate (enforced by the app, not just by policy)

A listing enters an edition snapshot only if **all** of these are true. A database function and the
snapshot builder both check them:

1. Verification level ≥ 2 (or ≥ 1 for a consultation edition, shown with a visible "to be confirmed" label).
2. Not overdue for re-verification by more than 3 months.
3. Permission satisfies its entity-type rule (section 3) **for that channel** (web, print or export).
4. Any emergency claim is at level 3 with a cited authority.
5. No blocking validation flags (placeholder text, "verify" markers, broken required fields, unresolved duplicate).
6. Not withdrawn, closed or under review.

**Edition sign-off:** the app produces a pre-publication report. It lists counts by status, everything
excluded and why, changes since the last edition, emergency items and their sources, and items due soon.
The Publisher approves it. Emergency sections need a second reviewer's approval. The report is kept with
the edition record.

## 9. Cleaning up the existing data (first verification campaign)

1. Import everything as level 0 with permission unknown (PROPOSAL2 migration).
2. Classify all 215 rows by entity type (section 3). Resolve duplicates, and remove or merge placeholder entries.
3. **Type A/B first.** These can be checked against official sources without contacting anyone, and quickly
   give a credible core directory.
4. **Emergency sections** (Communications sheet): check every number, frequency and designation against
   the current official source. Second-reviewer sign-off.
5. **Type C/D/E outreach.** Send the consent request (section 5.2) by email, phone or in person, prioritising
   essential services such as health, food, fuel, halls and accommodation. Track responses in the app.
   Follow up twice, then leave out any listing still without the required permission.
6. Re-check the 27 Corrections Register items. Each one is closed only when the listing reaches level 2.
7. Publish the first SVRH **consultation edition**, using the publication gate's consultation rules, with
   a prominent invitation to correct it. Publish the final edition after the consultation window closes.

## 10. App features this adds to PROPOSAL2

| Feature | Fits into PROPOSAL2 record |
|---|---|
| `entity_type`, verification level, `verified_at`/`verified_by`, `next_review_due` | Listing revision, Verification and permission |
| Per-field source and evidence references (private) | Verification and permission |
| Permission records per channel (web, print, export) with evidence | Verification and permission |
| Validation flags (placeholder, "verify" markers, link and phone checks, duplicates) | Listing revision; edition validation |
| Re-verification queue and overdue auto-exclusion | Editor workspace |
| Consent request generator with collection notice | Editor workspace |
| Withdrawal and takedown workflow with timers | Correction |
| Pre-publication report and two-person emergency sign-off | Publication edition |
| "Last confirmed" date on every listing (web and PDF) | Public directory, PDF template |
| Audit log | Editorial audit event |

## 11. Ongoing governance

- **Each edition:** gate report signed off; emergency review; link check; errata published.
- **Quarterly:** Custodian reviews takedown and correction turnaround times, overdue verifications and access
  lists, and runs a backup restore test.
- **Annually:** committee reviews the policies, checks for law changes (Privacy Act reforms are ongoing),
  renews insurance, and re-checks emergency sources before the fire season.
- **Open-source releases:** pull requests that change public data selection, the publication gate or
  templates need a maintainer review against this plan.

## Acceptance criteria

1. Phase 0 items 0.1–0.6 are complete, with the Red Cross agreement and legal advice on file, before live data is imported.
2. No listing in a published edition fails any publication gate condition. Automated tests try to publish
   records that violate each rule and confirm they're excluded.
3. Every published field can be traced to a source, a date and an editor. Every type C/D/E listing has a
   permission record for each channel it appears in.
4. A test withdrawal request is removed from the website within the policy time, with an audit trail.
5. Public outputs (site, search index, PDF, exports) contain no private fields. This is covered by the access
   tests in PROPOSAL2 acceptance item 3.
6. The repository, including its history, contains no real directory data or credentials.
