---
name: academy-whatsapp
description: Describe what this skill does and when to use it.
---
%%

---

name: academy-whatsapp
description: Generate polite Bengali WhatsApp messages and wa.me links for admission confirmation, fee due reminders, and batch notices.
---

When asked to prepare WhatsApp messages or reminders:

1. Read `SOUL.md` and `01_admissions_and_students/`.
2. Generate ready-to-send Bengali WhatsApp messages along with `https://wa.me/88<phone>?text=<url_encoded_message>` links for:
   - Admission confirmation
   - Fee due reminders (only students with `due_amount > 0`)
   - Batch schedule / holiday / class notices
3. Append a summary line to `log.md` without inventing phone numbers or amounts.

%%
