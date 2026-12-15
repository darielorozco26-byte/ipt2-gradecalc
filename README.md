# ipt2-gradecalc

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.

[![CI](https://github.com/darielorozco26-byte/ipt2-gradecalc/actions/workflows/ci.yml/badge.svg)](https://github.com/darielorozco26-byte/ipt2-gradecalc/actions/workflows/ci.yml)


## Team

Team description: We are Dariel and Michael, building the ipt2-gradecalc project for IT 316.

| Role      | Name                  | GitHub username        |
|-----------|-----------------------|------------------------|
| Partner A | Dariel Orozco         | darielorozco26-byte    |
| Partner B | Michael Mollaneda     | mollanedamichael9-ops  |

## How to run the tests

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --cov=grades --cov-report=term-missing
```
