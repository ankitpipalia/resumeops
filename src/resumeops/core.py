from __future__ import annotations

import json
import re
from pathlib import Path

KEYWORDS = {
    "cloud": ["aws", "azure", "gcp", "cloud"],
    "containers": ["kubernetes", "docker", "eks", "aks", "helm", "argocd"],
    "iac": ["terraform", "terragrunt", "ansible", "cdk"],
    "observability": ["prometheus", "grafana", "datadog", "cloudwatch", "loki"],
    "security": ["iam", "security", "governance", "control tower", "network policy"],
    "programming": ["python", "bash", "powershell", "go", "java"],
    "data": ["postgresql", "sql", "rds", "vector", "bedrock", "rag", "llm"],
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def extract_matches(text: str) -> dict[str, list[str]]:
    lowered = text.lower()
    matches: dict[str, list[str]] = {}
    for category, terms in KEYWORDS.items():
        hits = []
        for term in terms:
            pattern = re.compile(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])")
            if pattern.search(lowered):
                hits.append(term)
        if hits:
            matches[category] = hits
    return matches


def load_profile(path: Path) -> dict:
    return json.loads(read_text(path))


def flatten_profile(profile: dict) -> str:
    parts: list[str] = []
    for value in profile.values():
        if isinstance(value, str):
            parts.append(value)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, dict):
                    parts.extend(str(v) for v in item.values())
        elif isinstance(value, dict):
            parts.extend(str(v) for v in value.values())
    return "\n".join(parts).lower()


def score_profile(profile: dict, jd_text: str) -> dict:
    profile_text = flatten_profile(profile)
    jd_matches = extract_matches(jd_text)
    total_terms = 0
    matched_terms = 0
    gaps: list[str] = []
    for terms in jd_matches.values():
        for term in terms:
            total_terms += 1
            if term in profile_text:
                matched_terms += 1
            else:
                gaps.append(term)
    score = round((matched_terms / total_terms) * 100) if total_terms else 0
    return {"score": score, "matched_terms": matched_terms, "total_terms": total_terms, "gaps": sorted(set(gaps))}


def suggest_bullets(profile: dict, jd_text: str) -> list[str]:
    jd_matches = extract_matches(jd_text)
    strengths = ", ".join(sorted({term for terms in jd_matches.values() for term in terms}))
    base = profile.get("target_summary", "Engineer with production cloud experience")
    return [
        f"Align summary to emphasize: {strengths}.",
        f"Rewrite top bullets to show measurable outcomes around {strengths}.",
        f"Use the summary baseline: {base}",
    ]


def render_tailoring_brief(profile: dict, jd_text: str) -> str:
    score = score_profile(profile, jd_text)
    matches = extract_matches(jd_text)
    lines = [
        "# Tailoring Brief",
        "",
        f"- Score: {score['score']}/100",
        f"- Coverage: {score['matched_terms']} of {score['total_terms']} matched signals",
        f"- Missing keywords: {', '.join(score['gaps']) if score['gaps'] else 'None'}",
        "",
        "## JD Signals",
    ]
    for category, terms in matches.items():
        lines.append(f"- {category}: {', '.join(sorted(set(terms)))}")
    lines.extend(["", "## Rewrite Suggestions"])
    lines.extend(f"- {item}" for item in suggest_bullets(profile, jd_text))
    return "\n".join(lines) + "\n"
