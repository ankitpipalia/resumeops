# ResumeOps Knowledge

Inside this file, write complete knowledge about this project for use in new agentic sessions. Include all work we have done, our future plans, and things to implement. Document features that are not implemented or not working as expected. Include everything from your memory markdown. Explain the directory structure and rules to follow when updating the codebase. List all global packages/libraries we installed. Document any llama.cpp configuration, including where we downloaded LLM models locally if any. Provide complete knowledge transfer in this file. At the end, include our future plans and goals.

## Current state
- Project created on 2026-03-26 as a public portfolio-ready CLI.
- Initial implementation is deterministic and local-only. No API keys required.
- Primary purpose is resume tailoring for DevOps, platform engineering, SRE, and AI infrastructure roles.

## Implemented features
- JD text parsing into keywords and responsibility signals.
- Profile scoring against required signals.
- Tailoring brief generation with gaps and bullet suggestions.

## Not implemented yet
- PDF or LaTeX rendering.
- LLM-assisted rewriting backend.
- Web UI.

## Directory structure
- `src/resumeops/cli.py`: command-line entrypoint.
- `src/resumeops/core.py`: parsing, scoring, and tailoring logic.
- `examples/`: sample input files.
- `outputs/`: generated markdown artifacts.

## Rules
- Keep the tool deterministic by default.
- Do not commit private resumes or personal data beyond intentionally shared sample data.
- Prefer composable functions over hard-coded role-specific branches.

## Global packages or libraries installed
- None specifically for this project beyond Python standard packaging.

## Future plans and goals
- Add role packs for Canada jobs.
- Add LaTeX template emitters.
- Add batch scoring over multiple JDs.
