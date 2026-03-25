from __future__ import annotations

import argparse
from pathlib import Path

from .core import extract_matches, load_profile, read_text, render_tailoring_brief, score_profile


def cmd_analyze_jd(args: argparse.Namespace) -> int:
    jd_text = read_text(Path(args.jd))
    matches = extract_matches(jd_text)
    for category, terms in matches.items():
        print(f"{category}: {', '.join(sorted(set(terms)))}")
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    profile = load_profile(Path(args.profile))
    jd_text = read_text(Path(args.jd))
    result = score_profile(profile, jd_text)
    print(f"score={result['score']}")
    print(f"coverage={result['matched_terms']}/{result['total_terms']}")
    if result["gaps"]:
        print("gaps=" + ", ".join(result["gaps"]))
    return 0


def cmd_tailor(args: argparse.Namespace) -> int:
    profile = load_profile(Path(args.profile))
    jd_text = read_text(Path(args.jd))
    output = render_tailoring_brief(profile, jd_text)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output, encoding="utf-8")
    print(out_path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="resumeops")
    sub = parser.add_subparsers(dest="command", required=True)

    analyze = sub.add_parser("analyze-jd")
    analyze.add_argument("jd")
    analyze.set_defaults(func=cmd_analyze_jd)

    score = sub.add_parser("score")
    score.add_argument("--profile", required=True)
    score.add_argument("--jd", required=True)
    score.set_defaults(func=cmd_score)

    tailor = sub.add_parser("tailor")
    tailor.add_argument("--profile", required=True)
    tailor.add_argument("--jd", required=True)
    tailor.add_argument("--out", required=True)
    tailor.set_defaults(func=cmd_tailor)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
