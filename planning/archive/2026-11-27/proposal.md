# Proposal: Open-source Community Directory web app (SvelteKit + Supabase + Netlify)

## Context

The Tumbarumba Region & Upper Murray Community Directory is maintained today in an Excel workbook
(`MASTER_Community_Directory_…xlsx`) and hand-assembled into a 64-page A5 consultation booklet
(`1011_…_A5_Sample.pdf`). This is slow and error-prone: corrections are tracked in a separate
sheet, consent and verification status sit in free-text notes, and the index and contents page
numbers are done by hand.

Goal: an open-source, **multi-directory** web app that:
1. stores directory data in a proper database, with verification and consent tracking,
2. lets a small editor team (later, access-controlled community editors) maintain it,
3. publishes a public, searchable web directory, and
4. generates a print-ready A5 booklet PDF matching the current sample's layout.

Other communities (e.g. other RediCommunities programs) can run their own directory on the same code.

## What the source material contains

**Workbook (15 sheets):**
- *Introduction*: about text, consultation steps, scope, official-advice disclaimer, contact.
- *Communications and Local Arrangements*: about 12 different reference tables. These are: emergency
  quick reference, ABC emergency radio, local radio, newspapers/websites, Neighbourhood Safer Places,
  communications alternatives, heat refuges, community-led refuges, UHF CB channels, mental-health
  lines and animal welfare. Each table has its own 4–5 columns and its own notes.
- *10 locality listing sheets* (Tumbarumba, Batlow, Courabyra, Jingellic, Khancoban, Laurel Hill,
  Rosewood, Tooma & Maragle, Snowy Valleys regional, Upper Murray VIC) with **one shared schema**:
  Name, Category, Adaptive Capacities (Connection / Knowledge / Security / Wellbeing), Description,
  Phone, Email, Website, Address/Area, Hours/Meetings, Notes, and sometimes Consent.
- *Locality Profiles*: per-locality summary fields.
- *Corrections Register*: ID, locality, entry, change type, correction, source, status, applied,
  next action, date.
- *A5 Booklet Structure*: the section order of the booklet.

**PDF:** A5 (419×595 pt), 64 pages. It has:
- a cover and contents page
- a running header ("DRAFT … COMMUNITY DIRECTORY") with page numbers
- numbered sections 1–8, each starting on a new page
- listings grouped by category headings, each entry shown as a card: name, category,
  "Supports: …", description, Phone/Email/Website/Address/Hours
- reference tables, locality profile tables and an alphabetical index (Entry / Locality / Category)
- a feedback page and a private household-plan appendix with blank fields to fill in

## Recommended architecture

| Concern | Choice | Why |
|---|---|---|
| App framework | **SvelteKit (Svelte 5, TypeScript)** with `@sveltejs/adapter-netlify` | As requested; SSR for the public site, form actions for editing |
| Database / auth / storage | **Supabase** (Postgres + Row Level Security, Auth with magic links, Storage for PDFs and images) | The free tier covers this scale (hundreds of entries); RLS gives role-based access without a custom backend |
| Hosting | **Netlify free tier** | Static assets plus SSR functions; deploy previews for each PR |
| PDF engine | **HTML + CSS Paged Media, laid out by Paged.js**, saved to PDF by **headless Chromium (Playwright)** | One set of Svelte components renders both the web page and the booklet. Paged.js gives page-numbered TOC/index (`target-counter`), running headers, `break-before` and A5 `@page` rules |
| Where PDFs are built | **GitHub Actions** (free for public repos) runs Playwright against the `/print` route and uploads the result to Supabase Storage. Editors can also preview live in the browser and use *Print → Save as PDF* | Chromium is too large and slow for Netlify's free functions (10 s limit). Actions has no such limit and gives reproducible builds |
| Spreadsheet import | **SheetJS (`xlsx`)** or **ExcelJS** in a Node import script plus an admin upload page | Needed once to migrate the current workbook, and reusable by other communities with a similar spreadsheet |
| Validation | **Valibot** or **Zod** schemas shared between forms, the importer and the DB types | One source of truth |
| Testing | Vitest (unit), Playwright (e2e and PDF smoke tests) | Playwright is already needed for PDFs |

## Data model (Supabase / Postgres)

All content tables carry `directory_id`, so many directories can share one database.

- `directories`: slug, title, subtitle, region, edition label, branding (colours, cover image),
  disclaimer text, contact
- `localities`: directory_id, name, slug, sort_order, group (e.g. "Township", "Surrounding",
  "Regional", "Upper Murray VIC"), intro text
- `categories`: directory_id, name, sort_order
- `capacities`: a fixed lookup (Connection, Knowledge, Security, Wellbeing), with a join table `entry_capacities`
- `entries`: locality_id, category_id, name, description, phone, email, website, address,
  hours, **internal_notes** (never published), **verification_status** (pending / verified / flagged
  closed), **consent_status** (not asked / pending / granted / refused), last_verified_at,
  **published** (boolean), timestamps. Each entry has exactly one locality and one category,
  which also fixes the Courabyra Wines duplicate.
- `content_blocks`: directory_id, key (e.g. `about`, `official_advice`, `feedback`), markdown
  body, sort_order. Holds the Introduction-sheet prose.
- `info_tables` and `info_table_rows`: a generic titled table with `columns jsonb`, `rows jsonb`,
  intro and footnote. This holds every heterogeneous Communications sub-table without needing
  12 separate schemas.
- `locality_profiles`: locality_id plus the profile fields
- `corrections`: replaces the Corrections Register. Fields: entry_id (nullable for new entries),
  change type, proposed change (jsonb diff), source, submitter contact (private), status
  (new / accepted / applied / rejected), reviewer, dates.
- `editions`: directory_id, label, published_at, **frozen JSON snapshot** of the content, PDF
  storage path. The printed booklet stays reproducible even after the data changes.
- `memberships`: user_id, directory_id, role (`owner` / `editor` / `contributor`)

**RLS policies:**
- Anonymous users can read published entries whose consent is granted, plus public content.
- Anonymous users can insert into `corrections`, but cannot read it.
- `editor` and `owner` roles can do full CRUD within their own directory.
- `contributor` (the later community-editing phase) can create and edit draft entries, which go
  into review rather than straight to publication.

## Application structure (SvelteKit routes)

```
src/routes/
  +page.svelte                     directory picker / landing
  [dir]/                           public directory site
    +page.svelte                   search + filters (locality, category, capacity)
    [locality]/+page.svelte        locality page with listings grouped by category
    emergency/+page.svelte         Communications & Local Arrangements tables
    suggest/+page.svelte           public "suggest a correction" form → corrections
  [dir]/print/+page.svelte         booklet layout (Paged.js); also the PDF build target
  admin/[dir]/
    entries/                       table view + edit form (with verification/consent fields)
    corrections/                   review queue: accept → apply to entry, reject
    content/  tables/  localities/ categories/  profiles/
    import/                        upload .xlsx → preview diff → commit
    editions/                      freeze a snapshot, trigger the PDF build, list past PDFs
src/lib/
  components/booklet/              Cover, Contents, SectionHeading, EntryCard, InfoTable,
                                   ProfileTable, AlphaIndex, FeedbackPage, PrivateAppendix
  server/supabase.ts               @supabase/ssr client (hooks.server.ts handles the session)
  import/xlsx.ts                   sheet → entries mapping (header row detection, capacities split)
  schemas/                         shared validation
scripts/
  import-xlsx.ts                   CLI importer
  build-pdf.ts                     Playwright: open /[dir]/print?edition=…, wait for Paged.js, page.pdf()
supabase/migrations/               schema + RLS + seed (fictional sample directory)
.github/workflows/                 ci.yml (lint, test), pdf.yml (on dispatch/edition publish)
```

## PDF booklet approach (the core requirement)

- The `/[dir]/print` route renders the edition snapshot with print-only CSS:
  `@page { size: A5; margin: …; @top-center { content: "DRAFT · " string(title) } @bottom-right { content: counter(page) } }`.
- **Section order is data-driven**, configured per directory and mirroring the "A5 Booklet Structure"
  sheet: cover → contents → about → emergency info → township → surrounding localities → regional →
  Upper Murray → locality profiles → index → feedback → private appendix.
- The **contents and alphabetical index** use `target-counter(attr(href), page)`. Paged.js
  fills in the real page numbers, which the spreadsheet notes say are currently added by hand.
- `EntryCard` uses `break-inside: avoid` so a listing never splits across pages. Category headings
  use `break-after: avoid`.
- A "DRAFT / Consultation" watermark and the edition date are toggled per edition.
- The private appendix is a **static template of blank fields only**. No household data is ever stored.
- A Playwright script produces the PDF (`page.pdf({ preferCSSPageSize: true, printBackground: true })`).
  It runs in GitHub Actions, triggered from the admin "Publish edition" button through
  `repository_dispatch`, and uploads the result to Supabase Storage. The same script runs locally
  with `npm run pdf`.
- Fonts are self-hosted open fonts (e.g. Atkinson Hyperlegible or Source Sans 3) for
  licensing and readability. The sample PDF uses Arial and Calibri, which can't be redistributed.

## Open-source considerations

- **Code licence:** MIT or Apache-2.0. Recommended: Apache-2.0 for its patent grant.
- **Do not commit the real workbook or PDF.** They contain personal names, phone numbers and emails,
  and the spreadsheet itself says consent must be confirmed before publication. The repo ships a
  **fictional seed directory** instead. Real data lives only in Supabase.
- Public directory data could later be released as CC BY 4.0 JSON exports per edition, once consent is granted.
- Include README, CONTRIBUTING, CODE_OF_CONDUCT and `.env.example`, plus a "Deploy your own" guide
  (fork → create a Supabase project → run migrations → connect Netlify).
- Red Cross / RediCommunities branding should be optional per-directory config, not baked into code.
  Check with the program about logo and name use.

## Free-tier caveats

- **Supabase free projects pause after about 7 days of inactivity.** Mitigations: a scheduled
  GitHub Action that pings the database weekly, and regular editions, whose JSON snapshots also act
  as backups. Free tier also has no point-in-time recovery, so the weekly Action can run `pg_dump`
  into a private artifact.
- **Netlify free** has a monthly credit/bandwidth allowance and a 10 s function timeout. That's fine
  for SSR pages. This is why PDF generation is kept off Netlify.
- Supabase Auth's built-in SMTP is rate-limited to a handful of emails per hour. That's fine for a
  small editor team; add a free SMTP provider (e.g. Resend) before opening up community editing.

## Phased delivery

1. **Foundation.** Repo, SvelteKit + TypeScript + adapter-netlify, Supabase migrations with RLS,
   fictional seed data, CI.
2. **Import.** xlsx importer that maps the 10 listing sheets, Introduction, Communications sub-tables,
   Profiles and Corrections into the schema. Import the real workbook into the private Supabase
   project and reconcile duplicates.
3. **Admin editing.** Magic-link login, entry CRUD with verification/consent fields, corrections review queue.
4. **Booklet PDF.** The print route and components matched against the sample PDF page by page,
   the Playwright build script, the GitHub Action and editions.
5. **Public site.** Search and filters, locality pages, emergency page, public correction form
   (with a spam guard such as Cloudflare Turnstile or a honeypot).
6. **Multi-directory and community editing.** Directory creation, invitations, contributor role
   with draft → review workflow, audit log.

## Verification

- `npm run check && npm run test` (svelte-check, Vitest for importer mapping and schemas).
- Importer test: import the real workbook locally (not committed). Assert per-sheet row counts
  (e.g. Tumbarumba ≈115 entries, Batlow ≈25) and that capacities split correctly.
- RLS tests: with the anon key, confirm unpublished or unconsented entries, internal notes and
  corrections can't be read. Confirm an editor of directory A can't write to directory B.
- PDF check: `npm run pdf -- --dir tumbarumba`, then confirm:
  - page size is A5
  - sections start on new pages
  - the TOC and index page numbers match the real pages
  - no entry card is split across pages
  - the result visually matches the sample. Playwright screenshot tests of key pages guard against regressions.
- Deploy a Netlify preview and run the e2e flow: log in → edit an entry → submit a public
  correction → accept it → publish an edition → download the PDF.
