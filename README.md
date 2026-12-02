# ats-keyword-gap

People tailoring one resume to one job.

Every must-have term is in the resume or named as a gap. A number in the resume must already be in the notes.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/ats-keyword-gap
```

Manual:

```bash
cp -r skills/ats-keyword-gap ~/.claude/skills/ats-keyword-gap
```

## Command

```bash
python skills/ats-keyword-gap/scripts/check.py check skills/ats-keyword-gap/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
