# ResumeOps Agent Notes

## Commands
- `python -m compileall src`
- `python -m resumeops.cli analyze-jd examples/sample_jd.txt`
- `python -m resumeops.cli score --profile examples/master_profile.json --jd examples/sample_jd.txt`

## Conventions
- Keep output deterministic.
- Prefer standard library unless a dependency is justified.
- Maintain clean markdown output suitable for git diffs.
