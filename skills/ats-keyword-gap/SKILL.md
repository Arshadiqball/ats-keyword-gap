---
name: ats-keyword-gap
description: "Checks a resume against the job's must-have terms and rejects any number that is not in the candidate's notes. Use when tailoring a resume, matching ATS keywords, or editing a job application."
license: MIT
---

# ATS keyword gap

Every must-have term is in the resume or named as a gap. A number in the resume must already be in the notes.

This is for People tailoring one resume to one job. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the resume, the must-have terms from the posting, and the notes that hold the real numbers.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "resume": "I used SQL and Excel to build the weekly ops report for 4 years.",
  "notes": "SQL, Excel, 4 years on the ops report.",
  "must_terms": [
    "SQL",
    "Excel"
  ],
  "gaps": []
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

List the gaps first. Then the resume. Do not hide a missing term.

Ask: Ship it, or change it?
