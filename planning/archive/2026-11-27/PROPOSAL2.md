# Community Directory Web App Proposal

Prepared for the Tumbarumba Region and Upper Murray directory project, 27 November 2026.

Build an open-source SvelteKit application that turns the existing workbook into a maintained community directory and produces repeatable A5 PDF editions. Use Supabase for editorial data and editor accounts, and Netlify for the website. Generate PDFs locally first, with an optional automated publishing job later.

The first milestone should prove that the data can produce a good booklet. Pagination, the alphabetical index, and the distinction between public information and editorial notes are the main design challenges. A searchable website and editing screens can then use the same underlying records.

## Existing material and implications

The project contains:

- `MASTER_Community_Directory_Tumbarumba_Upper_Murray_UPDATED_261126 10.xlsx`: 15 worksheets, including 10 listing sheets, introductory material, communications and local arrangements, an A5 booklet plan, a corrections register, and locality profiles.
- `1011_Tumbarumba_Region_Upper_Murray_Community_Directory_A5_Sample.pdf`: a 64-page A5 booklet, measuring 148 × 210 mm. Its metadata identifies an earlier master spreadsheet dated 29 October 2026; the cover dates the sample 10 November 2026.

The workbook contains **215 named listing rows before deduplication**:

| Listing sheet | Rows |
| --- | ---: |
| Tumbarumba | 116 |
| Batlow | 26 |
| Courabyra | 2 |
| Jingellic | 2 |
| Khancoban | 2 |
| Laurel Hill | 8 |
| Rosewood | 5 |
| Tooma & Maragle | 4 |
| Snowy Valleys regional | 3 |
| Upper Murray Victoria | 47 |

The sample uses blue section banners, burgundy category headings, two-column listing blocks, running headers, page numbers, tables, a cover photograph, and a diagonal draft watermark. It includes locality profiles, an alphabetical index, feedback information, and household planning prompts. These provide a practical specification for the first PDF template.

The new app should follow the workbook's updated content and booklet plan. The sample's 64 pages and existing contents page numbers are references, rather than fixed requirements. For example, the sample states 108 Tumbarumba listings while the newer workbook has 116 rows.

Several import decisions need explicit handling:

- The sheet name `Upper Muarry (VIC)` contains a spelling error already acknowledged in the booklet plan. Preserve its source identity while displaying “Upper Murray”.
- Categories include variants such as “Food-Store” and “Food Store”, and capacity tags appear in different orders with inconsistent whitespace. Normalise these through a reviewable mapping.
- The corrections register has 27 records, including applied changes and pending verification or content. Import their status and provenance rather than reapplying every correction.
- A `Consent` column appears only on the regional listing sheet. Its values include `HIGH` and `Pending verification`; neither establishes consent. Treat missing or ambiguous permission as unknown.
- The booklet plan refers to a `Private Appendix Prompts` sheet that is absent from this workbook. The PDF contains planning prompts that can inform a separately reviewed blank worksheet template.

## Proposed first release

The application should support three activities: finding community information, maintaining it, and publishing an edition.

**Public directory:** Visitors can browse by locality and category, search names and descriptions, filter by the four adaptive capacities—Connection, Knowledge, Security, and Wellbeing—and open individual listings. Display appropriate public contact details, the edition date, and verification information. Include locality profiles, approved reference information, a PDF download, and a way to suggest corrections. Prioritise readable mobile layouts and keyboard access.

**Editor workspace:** Invited editors can add and update listings, manage categories and locality profiles, record sources and permissions, review corrections, and see which records need verification. An administrator controls editor access and publishing. Public submissions enter a moderation queue and never directly change a listing.

**Booklet publishing:** A publisher chooses the edition title, date, consultation or final status, included sections, and optional locality scope. The application freezes the selected revisions, validates them, and produces a preview and PDF. Publication records identify which data and template produced each edition.

Start with one community directory and one principal A5 template. Keep the name, colours, locality ordering, and front matter configurable so other communities can reuse the project. Add maps, organisation accounts, multilingual content, and fully offline browsing after the publishing workflow works well.

## Architecture and hosting

| Component | Proposed choice | Purpose |
| --- | --- | --- |
| Application | SvelteKit with TypeScript | Public pages, editor workspace, server validation, and print templates |
| Website hosting | Netlify | Static public pages, deployment previews, and small server endpoints |
| Editorial database | Supabase PostgreSQL | Listings, revisions, verification, corrections, and editions |
| Editor accounts | Supabase Auth | Invitation-based editor and publisher access |
| File storage | Supabase Storage where needed | Private source material and approved publication assets |
| Workbook import | Node import command using ExcelJS, subject to a fixture trial | Read the actual workbook into staging records |
| PDF generation | HTML and print CSS, Paged.js, and Playwright Chromium | Controlled pagination and PDF output |
| Repository | Public GitHub repository | Source, issues, contributor documentation, and release automation |

SvelteKit has an official [Netlify adapter](https://svelte.dev/docs/kit/adapter-netlify). [ExcelJS](https://github.com/exceljs/exceljs) is a candidate for reading and writing XLSX files; validate it against this workbook before settling the importer.

```mermaid
flowchart TD
    Workbook[Existing Excel workbook] --> Import[Import preview and review]
    Import --> Drafts[Supabase editorial records]
    Editors[Invited editors] --> Drafts
    Drafts --> Edition[Publisher freezes an approved edition]
    Edition --> Public[Public data snapshot]
    Public --> Website[SvelteKit directory on Netlify]
    Public --> Renderer[Paged.js and Chromium publishing job]
    Renderer --> PDF[Versioned A5 PDF]
```

Publish the public site from an explicitly approved snapshot, with public pages and search data generated during deployment. Keep the editor workspace connected to Supabase. Batch public updates into deliberate releases, so routine edits do not trigger production deployments.

This approach keeps the last published directory and PDF available when the editorial database is temporarily unavailable. Show the snapshot's publication date. Provide an urgent withdrawal procedure that removes affected information from the next deployed snapshot and withdraws downloadable editions where necessary; previously downloaded copies cannot be recalled.

Use PostgreSQL migrations and a provider-independent JSON publication format. Document a local Supabase setup and a SvelteKit Node deployment option so a community can run the project without Netlify. Start with stable framework features and pin the chosen dependencies and rendering browser.

## Data model and migration

Use a small relational model with explicit publication controls:

| Record | Main information |
| --- | --- |
| Listing and listing revision | Stable ID, name, description, public contacts, address, hours, category, lifecycle status |
| Locality and listing locality | Locality identity, display order, state, and links to listings serving several areas |
| Category and capacity | Controlled terms and relationships to listings |
| Locality profile | Public description, facilities, communications, access considerations, hazards, review date |
| Reference section | Structured tables and narrative for communications, emergency information, and front matter |
| Verification and permission | Source, reviewer, date, scope, status, evidence reference, and next review date |
| Correction | Original register ID or submission, proposed change, review status, resolution |
| Publication edition | Frozen public content, selected revisions, template version, date, scope, artifact locations |
| Editorial audit event | Who changed or approved what and when |

Separate private editorial notes, submitter details, and permission evidence from fields that may appear publicly. A listing may have several locality associations without becoming several independent organisations. Preserve branch listings where contacts or services differ.

Keep publication approval, factual verification, and permission as separate states. An “Applied” correction does not prove verification or permission. Changes to a published listing create a new draft revision while the previous approved revision remains public until replaced or withdrawn.

Migration should proceed as follows:

1. Preserve the original workbook unchanged in a private source location. Record its checksum, sheet names, row numbers, and import batch ID.
2. Recognise each sheet's structure. Listing sheets, narrative sections, reference tables, profiles, and the corrections register need different mappings.
3. Stage records and show a reconciliation report. Account for all 215 named listing rows as imported records, proposed duplicates, or explicit exceptions. Flag missing fields and ambiguous values.
4. Normalise categories and capacity tags, retain phone numbers as text, and validate email and website formats without discarding the original values. Suggest likely duplicates for review.
5. Assign stable IDs. Link existing corrections to records where possible and retain unresolved links for editor review.
6. Import approved mappings transactionally. Track batches so a failed or accidental import can be reversed. Reimporting the same file must not create duplicates.

After migration, make the application the master record. Provide CSV or XLSX export for community review, including stable IDs. Later spreadsheet imports should show a proposed diff and conflicts with intervening edits; avoid silent two-way synchronisation.

## PDF production

Build a dedicated print template from the public edition snapshot. Reuse data formatting with the website while giving the booklet its own layout. Text should remain selectable and searchable.

The initial template should include:

- An A5 cover, edition date, consultation or final status, and a replaceable licensed image.
- Front matter and contents, followed by the approved emergency and communications sections.
- Locality and category sections using the sample's two-column listing style.
- Locality profiles, an alphabetical index, feedback details, and optional blank household planning sheets.
- Running headers, page numbers, repeated table headings, appropriate page breaks, and a draft watermark for consultation editions.

Use [Paged.js for contents page references](https://pagedjs.org/posts/en/build-a-table-of-contents-from-your-html/) and capture each listing's final page for the alphabetical index. The sample index lists names, localities, and categories; the workbook additionally requests final page numbers. Handle this during layout, then verify references after the final pagination pass. Do not hard-code page numbers or assume index generation is automatic.

Use [Playwright's PDF API](https://playwright.dev/docs/api/class-page#page-pdf) to render the paginated document with print backgrounds and the intended paper size. Wait for fonts, images, and pagination to finish. Test long listings, long URLs, missing contacts, tables spanning pages, and a listing too large to keep on one page. Prefer a clearly marked continuation over clipped content or unreadably small type.

**First delivery:** Provide a documented local publishing command that reads a frozen snapshot and creates the PDF. This proves the complete booklet without depending on serverless browser packaging or execution limits.

**Later automation:** Add a manually triggered or authenticated publishing job, such as GitHub Actions, that uses the same command. A publisher reviews the resulting artifact before promoting it to a public download. Keep internal consultation artifacts in private storage; public workflow logs and artifacts must contain only content already cleared for public release. The app can later expose job status and a download button.

Avoid generating the whole booklet during an ordinary Netlify request. A durable job with a recorded snapshot, retries, and visible failure state is a better fit for a long document.

Produce ordinary A5 pages first. For folded booklet printing, confirm the printer's requirements for page counts, blank padding, margins, and A4 imposition. Commercial bleed, CMYK, PDF/X, and accessible tagged PDF requirements need a separate production trial; a Chromium PDF should not be assumed to meet them. Keep the accessible HTML directory as a first-class output.

## Publication controls

The workbook distinguishes community knowledge, unverified facilities, official emergency roles, and private household information. Preserve those distinctions in both outputs.

Only approved public fields may enter a publication snapshot. The permission model should record the applicable publication permission or editorial basis, with specific review of personal contact details. A publicly visible consultation edition may include explicitly approved unverified material with appropriate labels, but ambiguous safety claims require resolution before publication. Internal review exports need separate access controls.

Require authoritative source references and review dates for emergency designations and similar claims. A facility's potential community use must not become an official evacuation or safer-place designation through categorisation. Store reusable emergency reference records where possible so repeated sections do not drift apart.

Keep household planning prompts blank for people to complete privately. Exclude household answers from the first release's database and public exports. Review rights to the cover photograph, fonts, text, and branding before redistributing them with an open-source project.

Enforce editor and publisher permissions in server operations and [Supabase Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security). Row restrictions alone do not hide private columns: use separate restricted records and explicit public field selection. Never expose service credentials to the browser. Test public access through APIs, generated pages, search files, and PDF downloads, including direct requests to unpublished IDs.

## Free tier feasibility and running costs

The data volume suggests that a small pilot can fit free hosting. Actual usage will depend more on deployments, PDF downloads, and publication frequency than on the initial listing count. The following published limits were checked on 27 November 2026; the existing accounts' dashboards determine their applicable plans.

| Service | Relevant published free allowance | Consequence |
| --- | --- | --- |
| Supabase | 500 MB database, 1 GB file storage, 5 GB egress, 50,000 monthly active users, and two active projects | A text directory and small editor group should be modest users; monitor PDFs, images, and private evidence |
| Supabase availability | Free projects can pause after a week of inactivity | Editorial access can be interrupted; retain an independently served published edition |
| Netlify credit plan | 300 credits per month; production deployments cost 15 credits, bandwidth 20 credits per GB, and requests 2 credits per 10,000 | Batch releases, compress assets, and avoid rendering a new PDF for each download |

Sources: [Supabase pricing](https://supabase.com/pricing), [Supabase project pausing](https://supabase.com/docs/guides/platform/free-project-pausing), and [Netlify credit plan allowances and rates](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/).

For illustration, four production deploys, 2 GB of delivery, and 100,000 web requests total approximately **120 Netlify credits**: 60 + 40 + 20, before function compute or other metered use. This is a planning example, not a traffic forecast. PDF downloads and the user's other sites can consume the remaining allowance. [Netlify pauses projects when credits are exhausted](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/).

An account created before 4 September 2025 may retain a [legacy Netlify plan](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-legacy-plans/legacy-pricing-plans/). Check the existing account before applying credit assumptions or changing plans.

Budget the pilot at **US$0 in hosting subscriptions if it stays within the applicable free allowances**, excluding domain registration, email delivery if needed, development, and printing. Check the chosen invitation and password recovery email configuration before onboarding editors. Upgrade when measured traffic, database availability, or backup needs justify it; Supabase currently advertises Pro from US$25 per month and Netlify Personal at US$9 per month. [Supabase paid pricing](https://supabase.com/pricing), [Netlify paid pricing](https://www.netlify.com/pricing/).

Export the database regularly to private off-site storage and test restoration. Back up stored files separately: [Supabase recommends exports for free projects, and database backups exclude Storage objects](https://supabase.com/docs/guides/platform/backups). Retain approved edition snapshots and PDFs as publication records, with a policy for replacing or withdrawing outdated downloads.

## Open source project

Use a public repository for reusable code, migrations, templates, documentation, and fictional demonstration data. Keep live data, raw consultation files, private evidence, and credentials outside that repository. Review the existing XLSX and PDF before making a repository public; a software licence does not establish redistribution rights for their contents.

The default software licence recommendation is **MIT**, an [OSI-approved licence](https://opensource.org/license/mit) that allows other communities to reuse and adapt the application with attribution notices. If requiring distributed modifications or hosted adaptations to remain open is a core objective, evaluate a copyleft alternative before the first release. Document a separate rights policy for directory content, photographs, and branding.

The initial repository should include a README, licence, contribution guide, code of conduct, security reporting instructions, issue templates, a roadmap, environment variable examples, and a dependency lockfile. Contributors should be able to run the app and produce a demonstration PDF without access to production accounts.

Keep imports, publication rules, and PDF rendering in testable modules. Include schema migrations and a documented data export route so the project remains portable. Use pull request checks for types, formatting, critical behaviour, and production builds. Require a publishing review for changes to templates or public data selection.

Nominate a technical maintainer and a community editor responsible for content review. Record who can approve editions, handle correction requests, and transfer hosting ownership. Plan periodic verification and dependency maintenance alongside feature development.

## Delivery plan and acceptance

Indicative effort assumes one experienced developer, one directory, one print template, and timely access to a community reviewer. These are planning ranges, not a fixed quote; content verification and asset permissions can extend calendar time.

| Phase | Deliverable | Developer effort |
| --- | --- | --- |
| 1 | Import inspection, reconciliation, and representative PDF layout trial | 3–5 days |
| 2 | Schema, migrations, repeatable import, permissions, and basic editing | 5–8 days |
| 3 | Public browsing and search, profiles, and moderated corrections | 4–6 days |
| 4 | Complete A5 edition pipeline, contents and index, publisher review | 5–8 days |
| 5 | Deployment, backup restoration trial, contributor setup, and pilot fixes | 3–5 days |

Total: approximately **20–32 developer days**, commonly six to ten calendar weeks with review cycles. Optional automated remote PDF jobs, additional print formats, and extensive data cleanup are additional scope.

Acceptance should demonstrate that:

1. Every original listing row is accounted for, the 27 register records retain their status, and repeating an import creates no accidental duplicates.
2. An editor can amend a listing, a publisher can approve its revision, and both public HTML and PDF use that edition's frozen content.
3. Anonymous users cannot retrieve drafts, private notes, submission contacts, permission evidence, or internal PDFs through any public output.
4. A complete PDF preserves the sample's useful structure, has correct contents and index references, and shows no clipped text, broken tables, or lost listings. Its page count follows content rather than the sample's 64 pages.
5. A downloaded edition remains usable offline, and the published site remains usable when the editorial database is unavailable.
6. A contributor can run the fictional example locally, generate its PDF, and restore a test database from documented backups.

The first concrete development step is a **workbook import and PDF proof of concept**. It should reconcile all listing rows, render representative cover, listing, table, and profile pages, and demonstrate contents and index pagination. Use that result to settle the print approach and data mappings before building the full editor workspace.
