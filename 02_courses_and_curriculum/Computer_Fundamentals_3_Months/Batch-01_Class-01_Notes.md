---
title: Class-01 Notes — Computer Fundamentals (Batch-01)
description: "প্রথম ক্লাসের নোট: কম্পিউটার পরিচিতি, হার্ডওয়্যার-সফটওয়্যার ও Windows ফাইল ম্যানেজমেন্ট।"
course: Computer Fundamentals (3 Months)
batch: Batch-01
class_number: 1
class_date: 2026-12-13
topics:
  - Computer Introduction
  - Hardware and Software
  - Windows File Management
type: class_notes
tags:
  - curriculum
  - computer-fundamentals
  - batch-01
  - class-01
---
# Class-01 Notes — Computer Fundamentals (Batch-01)

**কোর্স:** Computer Fundamentals (3 Months)  
**ব্যাচ:** Batch-01  
**ক্লাস:** 01  
**তারিখ:** 2026-12-13  
**সম্পর্কিত অ্যাসাইনমেন্ট:** [Batch-01 Class-01 Practice Assignment](./Batch-01_Class-01_Assignment.md)

## শেখার লক্ষ্য
এই ক্লাস শেষে শিক্ষার্থী পারবেন:
1. কম্পিউটার কী এবং এটি কীভাবে কাজ করে — সংক্ষেপে ব্যাখ্যা করতে
2. Hardware ও Software আলাদা করতে এবং উদাহরণ দিতে
3. Windows-এ Folder/File তৈরি, কপি, মুভ, রিনেম ও ডিলিট করতে

---

## 1. কম্পিউটার পরিচিতি (Computer Introduction)

### কম্পিউটার কী?
কম্পিউটার এমন একটি ইলেকট্রনিক ডিভাইস যা **Input** নেয়, **Processing** করে, এবং **Output** দেয়। প্রয়োজনমতো তথ্য **Storage**-এ সংরক্ষণ করে।

### মৌলিক কাজের চক্র (IPO)
1. **Input** — কীবোর্ড, মাউস, মাইক্রোফোন দিয়ে তথ্য দেওয়া
2. **Process** — CPU তথ্য প্রক্রিয়া করে
3. **Output** — মনিটর, প্রিন্টার, স্পিকারে ফলাফল দেখা/শোনা
4. **Storage** — HDD/SSD-তে ফাইল সংরক্ষণ

### কেন শিখব?
- অফিস ও ফ্রিল্যান্সিং কাজের ভিত্তি
- ফাইল সংগঠিত রাখা
- পরবর্তী ক্লাসে MS Office / Internet ব্যবহারের প্রস্তুতি

---

## 2. হার্ডওয়্যার ও সফটওয়্যার (Hardware & Software)

### Hardware (হার্ডওয়্যার)
হাতে ধরা যায় এমন শারীরিক অংশ।

| ধরন | উদাহরণ |
| --- | --- |
| Input Device | Keyboard, Mouse, Scanner, Webcam |
| Output Device | Monitor, Printer, Speaker |
| Processing | CPU, RAM |
| Storage | HDD, SSD, Pendrive, Memory Card |

### Software (সফটওয়্যার)
কম্পিউটার চালানোর প্রোগ্রাম/নির্দেশনা — হাতে ধরা যায় না।

| ধরন | উদাহরণ |
| --- | --- |
| System Software | Windows, Linux, macOS |
| Application Software | MS Word, Chrome, Photoshop, VLC |
| Utility Software | Antivirus, File Zipper |

### মনে রাখার সহজ নিয়ম
- **Hardware = শরীর**, **Software = মন/নির্দেশনা**
- Hardware ছাড়া Software চলে না; Software ছাড়া Hardware কাজে লাগে না

### Lab Demo (ক্লাসে)
1. কেস খুলে না দেখিয়েই বাইরের পোর্ট/ডিভাইস চিহ্নিত করা (Monitor, Keyboard, Mouse, USB)
2. Windows Settings → System → About থেকে Device name / Windows version দেখা
3. Task Manager খুলে CPU/Memory ব্যবহার লক্ষ্য করা (`Ctrl + Shift + Esc`)

---

## 3. Windows ফাইল ম্যানেজমেন্ট (File Management)

### গুরুত্বপূর্ণ ধারণা
- **File** — ডকুমেন্ট, ছবি, ভিডিও ইত্যাদি একক আইটেম (যেমন: `notes.txt`)
- **Folder** — ফাইল রাখার কন্টেইনার
- **Path** — ফাইলের ঠিকানা (যেমন: `C:\Users\Student\Documents\Class01`)
- **Extension** — ফাইলের ধরন বোঝায় (`.docx`, `.jpg`, `.pdf`)

### File Explorer খোলা
- Shortcut: `Windows + E`
- বা Start → File Explorer

### আজকের হাতে-কলমে কাজ
Desktop-এ এই স্ট্রাকচার তৈরি করুন:

```text
Desktop
└── ATA_Class01
    ├── Notes
    ├── Practice
    └── Backup
```

### প্রয়োজনীয় অপারেশন
| কাজ | কীভাবে |
| --- | --- |
| New Folder | Right-click → New → Folder |
| Rename | ফোল্ডার সিলেক্ট → `F2` |
| Copy | সিলেক্ট → `Ctrl + C` → পেস্ট স্থানে `Ctrl + V` |
| Cut / Move | সিলেক্ট → `Ctrl + X` → `Ctrl + V` |
| Delete | সিলেক্ট → `Delete` (Recycle Bin-এ যায়) |
| Permanent Delete | `Shift + Delete` (সাবধানে) |
| Select All | `Ctrl + A` |
| Undo | `Ctrl + Z` |

### ভালো অভ্যাস
1. কোর্স/তারিখ অনুযায়ী ফোল্ডার নাম দিন (যেমন: `2026-12-13_Class01`)
2. Desktop জমজমাট না রেখে কাজের ফাইল Documents/কোর্স ফোল্ডারে রাখুন
3. গুরুত্বপূর্ণ ফাইলের Backup রাখুন (Pendrive / অন্য ড্রাইভ)

---

## ক্লাস শেষে Quick Check
1. Input, Process, Output-এর একটি করে উদাহরণ দিন।
2. Keyboard hardware না software?
3. Windows কি system software না application software?
4. `Windows + E` দিয়ে কী খোলে?

## পরবর্তী ক্লাসের ইঙ্গিত
- Keyboard typing practice
- Desktop icons, Start Menu, Taskbar
- Safe browsing basics — **PENDING** (সিলেবাস ফাইনাল হলে নিশ্চিত করা হবে)
