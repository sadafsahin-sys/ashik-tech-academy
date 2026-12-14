import csv
import os
import re
from datetime import datetime

INBOX_DIR = r"D:\Ashik_Tech_Academy\00_inbox"
CSV_FILE = r"D:\Ashik_Tech_Academy\00_inbox\applications.csv"

os.makedirs(INBOX_DIR, exist_ok=True)


def slugify(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", name.strip()).strip("_")
    return cleaned or "Applicant"


if not os.path.exists(CSV_FILE):
    print(f"CSV file not found: {CSV_FILE}")
else:
    with open(CSV_FILE, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("name") or row.get("Full Name") or "Unknown").strip()
            phone = (row.get("phone") or row.get("Phone / WhatsApp Number") or "PENDING").strip()
            course = (row.get("course") or row.get("Course") or "PENDING").strip()
            batch = (row.get("batch") or row.get("Preferred Batch") or "PENDING").strip()
            total_fee = (row.get("total_fee") or row.get("Total Course Fee") or "0").strip()
            paid_amount = (row.get("paid_amount") or row.get("Amount Paid Now") or "0").strip()
            method = (row.get("payment_method") or row.get("Payment Method") or "PENDING").strip()
            ref = (row.get("reference") or row.get("Payment Reference / TrxID") or "PENDING").strip()
            date_str = datetime.now().strftime("%Y-%m-%d")

            filename = f"{date_str}_{slugify(name)}.md"
            filepath = os.path.join(INBOX_DIR, filename)

            if os.path.exists(filepath):
                continue

            content = f"""---
type: online_application
status: inbox
submitted_date: {date_str}
name: {name}
phone: {phone}
course: {course}
batch: {batch}
total_fee: {total_fee}
paid_amount: {paid_amount}
payment_method: {method}
reference: {ref}
---

# Online Admission Application: {name}

- **Phone / WhatsApp:** {phone}
- **Course:** {course}
- **Batch:** {batch}
- **Total Course Fee:** {total_fee}
- **Paid Amount:** {paid_amount}
- **Payment Method:** {method}
- **Reference / TrxID:** {ref}
"""
            with open(filepath, mode="w", encoding="utf-8") as out:
                out.write(content)
            print(f"Created: {filename}")