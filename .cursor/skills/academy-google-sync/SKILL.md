---
name: academy-google-sync
description: Use when the user pastes Google Form responses, Google Sheet rows,
  CSV, or JSON of online student applications to import into 00_inbox/ for Ashik
  Tech Academy. Converts rows to Markdown application files without duplicates,
  logs the import, and prompts running academy-admission next.
---
# Academy Google Sync

Import online student applications from Google Form / Google Sheet pastes, CSV, or JSON into `00_inbox/` as clean Markdown files ready for `academy-admission`.

## When to use

- User pastes Google Form / Google Sheet rows
- User provides CSV or JSON application records
- User asks to sync / import online applications into the inbox

Do **not** create student profiles or receipts here — that is `academy-admission`'s job.

## Expected fields (per row)

| Field | Required | Notes |
| --- | --- | --- |
| `name` | yes | Applicant full name |
| `phone` | yes | WhatsApp / mobile |
| `course` | yes | Interested / admitted course |
| `batch` | no | Mark `PENDING` if missing |
| `total_fee` | no | Number; `PENDING` if missing |
| `paid_amount` | no | Number; default `0` if missing |
| `payment_method` | no | Cash / bKash / etc.; `PENDING` if missing |
| `reference` / `notes` | no | Free text |
| `timestamp` | no | Inquiry/submit time; else use today's date |

Never invent missing values. Keep unknowns as `PENDING`.

## Procedure

### 1. Read context

1. Read `SOUL.md`.
2. List `00_inbox/` (and `00_inbox/processed/` if useful) so you know which application files already exist.

### 2. Parse input rows

1. Accept pasted table rows, CSV, or JSON arrays/objects.
2. Normalize header aliases (e.g. `Name`/`নাম` → `name`, `Mobile`/`Phone` → `phone`, `Fee` → `total_fee`, `Paid` → `paid_amount`).
3. Skip empty rows. If a required field (`name`, `phone`, `course`) is missing, skip that row and report it — do not guess.

### 3. Write Markdown application files (no duplicates)

For each valid row:

1. Build a clean Latin filename from the name (spaces → underscores), e.g. `Tanvir_Ahmed`.
2. Prefer path: `00_inbox/YYYY-MM-DD_<Name>.md` using `timestamp` date when parseable, otherwise today's date.
3. **Deduplicate before write:**
   - Skip if the same path already exists in `00_inbox/` or `00_inbox/processed/`.
   - Also skip if an existing inbox file (any date prefix) clearly matches the same `phone` **and** `name` (case-insensitive).
   - Report skipped duplicates; do not overwrite.
4. Create each new file with frontmatter + body, for example:

```markdown
---
title: "Application — <Name>"
description: Online application imported for <Name> (<course>).
type: online_application
status: pending_admission
name: ""
phone: ""
course: ""
batch: ""
total_fee: 0
paid_amount: 0
payment_method: ""
reference: ""
timestamp: ""
imported_from: google-sync
tags:
  - inbox
  - online-application
---

# Application — <Name>

- **Name:**
- **Phone / WhatsApp:**
- **Course:**
- **Batch:**
- **Total Fee:**
- **Paid Amount:**
- **Payment Method:**
- **Reference / Notes:**
- **Timestamp:**
- **Import status:** pending — run `academy-admission` to process
```

Fill known fields from the row; leave the rest `PENDING` or `0` as appropriate.

### 4. Log + reply (Bengali)

1. Append a concise summary to `log.md` listing how many rows imported, skipped duplicates, and links to each new `00_inbox/` file.
2. In the chat reply (clear Bengali):
   - List the newly created `00_inbox/` file paths
   - Mention skipped duplicates / invalid rows
   - Tell the user to run **`academy-admission`** next to process those inbox files into student profiles / receipts

## Out of scope

- Do not assign `student_id`
- Do not write under `01_admissions_and_students/` or `03_accounts_and_billing/`
- Do not move files into `00_inbox/processed/` (admission skill does that after processing)
