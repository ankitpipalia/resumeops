# ResumeOps

ResumeOps is a local CLI for tailoring engineering resumes against job descriptions.
It extracts keywords, scores coverage, suggests rewritten bullets, and generates a structured tailoring brief for manual or agent-driven resume updates.

## Features
- Parse a job description into skill, platform, and responsibility signals
- Score a resume or profile against the JD
- Generate a tailoring brief with missing keywords and bullet rewrite ideas
- Deterministic output suitable for Git-based review workflows

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
resumeops analyze-jd examples/sample_jd.txt
resumeops score --profile examples/master_profile.json --jd examples/sample_jd.txt
resumeops tailor --profile examples/master_profile.json --jd examples/sample_jd.txt --out outputs/tailoring.md
```

## Project layout
- `src/resumeops/`: CLI and tailoring logic
- `examples/`: sample profile and JD files
- `outputs/`: generated tailoring briefs
- `knowledge.md`: project memory and handoff document

## Roadmap
- Add LaTeX resume rendering backends
- Add LinkedIn/Job Bank-friendly summary generation
- Add deterministic ATS keyword weighting by role family
