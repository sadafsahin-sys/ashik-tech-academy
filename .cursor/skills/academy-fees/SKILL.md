---
name: academy-fees
description: Describe what this skill does and when to use it.
---
\---
name: academy-fees
description: Check student fee dues, record new installment payments, create payment receipts, and update student profiles and log.md.
\---

When asked about dues or a new fee payment:
1\. Read `SOUL.md`, `01_admissions_and_students/`, `03_accounts_and_billing/`, and `03_accounts_and_billing/\_TEMPLATE_Receipt.md` (if it exists).
2\. If recording a new payment for an existing student:
&#x20;  \- Increase `paid_amount` and recalculate `due_amount = total_fee - paid_amount`.
&#x20;  \- Create a payment receipt file in `03_accounts_and_billing/` and link it in the student's profile.
3\. If asked to check dues:
&#x20;  \- Check all student profiles in `01_admissions_and_students/` where `due_amount > 0`.
&#x20;  \- Show each student's name, course, batch, paid amount, and due amount, plus the total collected and total due.
&#x20;  \- Provide a polite, ready-to-send Bengali reminder message for each due student.
4\. Append a concise summary to `log.md` and respond in clear Bengali.
