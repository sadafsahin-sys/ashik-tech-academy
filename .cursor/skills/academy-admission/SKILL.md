---
name: academy-admission
description: Use when a new online application file appears in 00_inbox/, or
  when a new student admission/registration is requested for Ashik Tech Academy.
  Creates student profile, auto-assigns student_id, fee receipt, Bengali
  WhatsApp confirmation with wa.me link, processes inbox file, and updates
  log.md.
---
# Academy Admission

Register a new student for Ashik Tech Solution & Computer Academy from a chat request or from an online application dropped in `00_inbox/`.

## When to use

- A new admission is requested in chat (name, phone, course, fee, payment, etc.)
- A new application / inquiry-to-admission file is placed in `00_inbox/` (unprocessed `.md` files outside `00_inbox/processed/`)

## Procedure

### 1. Read sources

Always read before writing:

- `SOUL.md`
- `01_admissions_and_students/_TEMPLATE_Student.md`
- `03_accounts_and_billing/_TEMPLATE_Receipt.md`

If the trigger is an inbox file, also read that file and extract name, phone, course, batch, admission date, total fee, paid amount, payment method, and any notes. Mark missing fields as `PENDING` — never invent values.

List `00_inbox/` (and skip anything already under `00_inbox/processed/`) when scanning for new applications.

### 2. Auto-assign next `student_id`

1. List real student profiles in `01_admissions_and_students/` (ignore `_TEMPLATE_Student.md` and other templates).
2. Read existing `student_id` values matching `ATCA-YYYY-NNN`.
3. Assign the next sequential ID for the current year, e.g. if the highest is `ATCA-2026-002`, use `ATCA-2026-003`.
4. If no IDs exist yet for the year, start at `ATCA-YYYY-001`.

### 3. Create student profile

1. Create `01_admissions_and_students/<Student_Name>.md` following `_TEMPLATE_Student.md` shape (frontmatter + body).
2. Use a clean Latin filename with underscores (e.g. `Tanvir_Ahmed.md`).
3. Set `due_amount = total_fee - paid_amount` (numeric BDT).
4. Keep unspecified fields as `PENDING` (e.g. `Next Payment Date`, batch if unknown).
5. Include `title` / `description` in frontmatter for OpenKnowledge.

### 4. Create receipt when paid

If `paid_amount > 0`:

1. Create a receipt in `03_accounts_and_billing/` using `_TEMPLATE_Receipt.md` fields (`type: fee_receipt`, `receipt_id`, date, student name/id, course, batch, amount, payment method, due after payment).
2. Suggested path: `03_accounts_and_billing/YYYY-MM-DD_<Student_Name>_receipt_<amount>`.
3. Link the receipt from the student profile Payment Log, and link the student profile from the receipt.

If `paid_amount` is 0 or missing, skip the receipt and leave payment notes as `PENDING`.

### 5. Bengali WhatsApp confirmation + click link

After records are written, output a ready-to-send Bengali WhatsApp confirmation that includes at least:

- Student name and `student_id`
- Course and batch
- Total fee, paid amount, due amount
- Academy name (Ashik Tech Solution & Computer Academy)
- Short welcome / next-step line

Also output a direct click link in this form:

`https://wa.me/88<phone>`

Build `<phone>` from the student's phone digits as stored (example: `01711000000` → `https://wa.me/8801711000000`). Strip spaces/dashes only; do not invent a different number.

### 6. Process inbox file + log

- If the admission came from `00_inbox/`: **move** the source file to `00_inbox/processed/` (create that folder if needed). If a move is not possible, mark the file processed in place (e.g. frontmatter `status: processed` + processed date) and note that in chat.
- Always append a concise summary line to `log.md` with links to the new student profile and receipt (if any).
- Reply in clear, practical Bengali (technical terms in English where standard).

## Naming & linking conventions

- Student path: `01_admissions_and_students/<First_Last>.md`
- Receipt path: `03_accounts_and_billing/YYYY-MM-DD_<First_Last>_receipt_<amount>.md`
- Use relative Markdown links between student ↔ receipt ↔ log
- Do not treat `_TEMPLATE_*.md` as live students when scanning IDs
