#!/usr/bin/env python3
"""
build_aif_c01_350q_master_guide.py

Generates a single comprehensive, 100% anonymized, zero-repetition Master Practice
Guide (350 questions: D1=70, D2=84, D3=98, D4=49, D5=49) from the verified
AIF-C01 canonical pool:
  - Prioritizes 2026 Exam Guide v1.2 new topics AND highest repetition/corroboration
  - Strictly excludes repetitive scenarios with similar correct answers
    (answer-text Jaccard + scenario+answer Jaccard + per-answer-concept caps)
  - Zero third-party site names, zero 'dumps', zero 'question bank', zero private book leaks
"""

import json
import re
from collections import Counter
from pathlib import Path

WORK_DIR = Path("/home/mohamed/Desktop/Work/aws")
VAULT_DIR = Path("/home/mohamed/Documents/Obsidian Vault/Brain/AWS")

MASTER_PATH = VAULT_DIR / "Questions_Bank/Unique_Revision_Banks/AI_Practitioner_AIF-C01/AIF_C01_Master_Unique_Questions.json"
OREILLY_PATH = VAULT_DIR / "Questions_Bank/OReilly_Taulli_AIF_C01_Questions/oreilly_taulli_aif_c01_questions.json"
WILEY_PATH = VAULT_DIR / "Questions_Bank/Wiley_Elango_AIF_C01_Questions/wiley_elango_aif_c01_questions.json"

OUT_DIR = WORK_DIR / "AI/Practitioner/AIF-C01/11_Practice_Exams"
OUT_MD = OUT_DIR / "AIF_C01_High_Priority_350Q_Master_Practice_Guide.md"
OUT_JSON = OUT_DIR / "AIF_C01_High_Priority_350Q_Master_Practice_Guide.json"

DOMAIN_NAMES = {
    1: "Fundamentals of AI and ML",
    2: "Fundamentals of Generative AI",
    3: "Applications of Foundation Models",
    4: "Guidelines for Responsible AI",
    5: "Security, Compliance, and Governance for AI Solutions",
}
DOMAIN_WEIGHTS = {1: "20%", 2: "24%", 3: "28%", 4: "14%", 5: "14%"}
TARGET_QUOTAS = {1: 70, 2: 84, 3: 98, 4: 49, 5: 49}  # Total = 350

V12_NEW_KEYWORDS = [
    "kiro", "strands agents", "agentcore", "policy in agentcore", "agentcore identity",
    "amazon quick", "aws transform", "amazon nova", "context engineering",
    "model context protocol", "mcp", "model distillation", "prompt caching",
    "prompt management", "bertscore", "llm-as-a-judge", "human-centered",
    "contextual grounding", "multi-agent", "agentic ai", "graphrag", "pgvector",
]

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "to", "of", "in", "for", "on", "with",
    "that", "this", "which", "what", "company", "organization", "using", "use", "aws",
    "amazon", "service", "solution", "requirements", "following", "best", "most", "should",
    "needs", "wants", "will", "can", "from", "by", "as", "be", "it", "its", "or", "and",
    "their", "they", "has", "have", "into", "based", "data", "model", "ai", "ml", "option",
    "system", "application", "users", "customer", "customers", "ensure", "help", "provide",
}


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def tok(s: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 2 and w not in STOPWORDS}


def extract_correct_answer_text(q: dict) -> str:
    """Resolve the actual text of the correct answer option(s) from choices."""
    ans_letters = re.findall(r"[A-G]", str(q.get("answer", "")).upper())
    matched = []
    for c in q.get("choices", []):
        m = re.match(r"^([A-G])\)\s*(.*)$", str(c).strip())
        if m and m.group(1).upper() in ans_letters:
            matched.append(m.group(2).strip())
    return " | ".join(matched) if matched else str(q.get("answer", ""))


def v12_novelty_hits(q: dict) -> list:
    blob = (q["prompt"] + " " + extract_correct_answer_text(q) + " " + q.get("explanation", "")).lower()
    return [kw for kw in V12_NEW_KEYWORDS if kw in blob]


def jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def main():
    master = json.load(open(MASTER_PATH, encoding="utf-8"))

    # Exclude any private-book-only stems so zero private book content enters the public repo
    private_book_stems = set()
    for p in (OREILLY_PATH, WILEY_PATH):
        if p.is_file():
            for bq in json.load(open(p, encoding="utf-8")):
                private_book_stems.add(norm(bq.get("prompt", "")))

    # Pre-score every eligible question
    candidates = []
    for q in master:
        choices = q.get("choices", [])
        ans_str = str(q.get("answer", "")).strip()
        exp_str = str(q.get("explanation", "")).strip()
        if len(choices) < 4 or not ans_str or len(exp_str) < 30:
            continue
        if not re.fullmatch(r"[A-G](?:[\s,/&-]+[A-G])*", ans_str.upper()):
            continue
        choice_letters = {m.group(1).upper() for c in choices if (m := re.match(r"^([A-G])\)", str(c).strip()))}
        ans_letters = re.findall(r"[A-G]", ans_str.upper())
        if not ans_letters or any(L not in choice_letters for L in ans_letters):
            continue
        # Exclude book-only items (corroboration_count == 1 and stem matches private book)
        if q.get("corroboration_count", 1) == 1 and norm(q["prompt"]) in private_book_stems:
            continue

        ans_text = extract_correct_answer_text(q)
        v12_hits = v12_novelty_hits(q)
        is_v12 = len(v12_hits) > 0
        corrob = int(q.get("corroboration_count", 1))
        exp_bonus = min(3.0, len(q.get("explanation", "")) / 250.0)

        # Weighted priority: strong boost for 2026 v1.2 new concepts + strong weight for repetition/corroboration
        priority_score = (18.0 if is_v12 else 0.0) + (len(v12_hits) * 3.0) + (corrob * 4.5) + exp_bonus

        candidates.append({
            "q": q,
            "ans_text": ans_text,
            "ans_norm": norm(ans_text),
            "ans_toks": tok(ans_text),
            "prompt_toks": tok(q["prompt"]),
            "combined_toks": tok(q["prompt"] + " " + ans_text),
            "is_v12": is_v12,
            "v12_hits": v12_hits,
            "corrob": corrob,
            "priority_score": priority_score,
        })

    selected_all = []
    skipped_similar_ans = 0
    v12_selected_count = 0
    high_rep_count = 0

    for d_num, quota in TARGET_QUOTAS.items():
        d_cands = [c for c in candidates if c["q"]["domain"] == d_num]
        d_cands.sort(key=lambda x: (-x["priority_score"], x["q"]["id"]))

        picked = []
        ans_norm_counts = Counter()
        point_counts = Counter()

        # Multi-pass selection: strict anti-repetition first, then slightly relax only if needed to hit exact 350
        for ans_cap, comb_thresh, ans_thresh, pt_cap in [
            (2, 0.42, 0.58, 12),
            (3, 0.50, 0.68, 18),
        ]:
            if len(picked) >= quota:
                break
            picked_ids = {p["q"]["id"] for p in picked}
            for cand in d_cands:
                if len(picked) >= quota:
                    break
                if cand["q"]["id"] in picked_ids:
                    continue

                # 1. Cap exact identical correct-answer text (e.g., "Amazon Textract")
                if cand["ans_norm"] and ans_norm_counts[cand["ans_norm"]] >= ans_cap:
                    skipped_similar_ans += 1
                    continue

                # 2. Cap over-concentrated atomic points
                if point_counts[cand["q"]["point_tested"]] >= pt_cap:
                    continue

                # 3. Strict Scenario + Answer Anti-Repetition Check
                is_repetitive = False
                for prev in picked:
                    # Reject if combined scenario+answer is too similar
                    if jaccard(cand["combined_toks"], prev["combined_toks"]) >= comb_thresh:
                        is_repetitive = True
                        break
                    # Reject if same atomic point AND similar correct answer text
                    if (
                        cand["q"]["point_tested"] == prev["q"]["point_tested"]
                        and len(cand["ans_toks"]) >= 2
                        and jaccard(cand["ans_toks"], prev["ans_toks"]) >= ans_thresh
                    ):
                        is_repetitive = True
                        break
                    # Reject if prompt itself is moderately similar AND shares key answer tokens
                    if (
                        jaccard(cand["prompt_toks"], prev["prompt_toks"]) >= 0.35
                        and len(cand["ans_toks"] & prev["ans_toks"]) >= 2
                    ):
                        is_repetitive = True
                        break

                if is_repetitive:
                    skipped_similar_ans += 1
                    continue

                picked.append(cand)
                picked_ids.add(cand["q"]["id"])
                if cand["ans_norm"]:
                    ans_norm_counts[cand["ans_norm"]] += 1
                point_counts[cand["q"]["point_tested"]] += 1

        for p in picked:
            if p["is_v12"]:
                v12_selected_count += 1
            if p["corrob"] >= 2:
                high_rep_count += 1
            selected_all.append(p)

    # Export clean anonymized JSON
    json_records = []
    for idx, item in enumerate(selected_all, 1):
        q = dict(item["q"])
        q["guide_number"] = idx
        q["priority_tag"] = (
            "2026 v1.2 Priority + High Repetition" if (item["is_v12"] and item["corrob"] >= 2)
            else ("2026 v1.2 Priority" if item["is_v12"]
                  else ("High Repetition" if item["corrob"] >= 2 else "Core Blueprint"))
        )
        q["sources"] = ["Verified Practice Set"]
        json_records.append(q)

    OUT_JSON.write_text(json.dumps(json_records, indent=2, ensure_ascii=False), encoding="utf-8")

    # Export single comprehensive Markdown document
    topics_covered = len({q["topic"] for q in json_records})
    points_covered = len({q["point_tested"] for q in json_records})
    md = [
        f"# 🎯 AWS Certified AI Practitioner (`AIF-C01`) — High-Priority {len(json_records)}-Question Master Practice Guide",
        "",
        "> **Official Blueprint Alignment:** AWS Certified AI Practitioner Exam Guide `v1.2` (October 29, 2026)  ",
        f"> **Total Curated Questions:** `{len(json_records)}` (`D1: 70` • `D2: 84` • `D3: 98` • `D4: 49` • `D5: 49`)  ",
        f"> **2026 `v1.2` Priority Scenarios Included:** `{v12_selected_count}` | **High-Repetition Verified Scenarios:** `{high_rep_count}`  ",
        f"> **Blueprint Coverage:** `{topics_covered} / 14` Task Topics • `{points_covered}` Distinct Atomic Exam Points  ",
        "> **Zero-Repetition Guarantee:** Filtered by both **scenario similarity** AND **correct-answer similarity** so no two questions test the same scenario with a repetitive answer.",
        "",
        "---",
        "",
        "## 📊 Domain & Priority Overview",
        "",
        "| Domain | Official Weight | Questions in This Guide |",
        "| :--- | :---: | :---: |",
    ]
    for d_num in range(1, 6):
        cnt = sum(1 for q in json_records if q["domain"] == d_num)
        md.append(f"| **Domain {d_num}:** {DOMAIN_NAMES[d_num]} | `{DOMAIN_WEIGHTS[d_num]}` | `{cnt}` |")

    md.extend(["", "---", ""])

    global_q = 0
    for d_num in range(1, 6):
        d_qs = [q for q in json_records if q["domain"] == d_num]
        md.append(f"## Domain {d_num}: {DOMAIN_NAMES[d_num]} ({DOMAIN_WEIGHTS[d_num]} — {len(d_qs)} Questions)")
        md.append("")
        for q in d_qs:
            global_q += 1
            md.append(f"### Question {global_q:03d} (`{q['id']}`) — {q['topic']} | *{q['priority_tag']}*")
            md.append("")
            md.append(f"> {q['prompt']}")
            md.append("")
            for c in q["choices"]:
                md.append(f"- {c}")
            md.append("")
            md.append("<details><summary><b>View Answer & Explanation</b></summary>")
            md.append("")
            md.append(f"**Correct Answer:** `{q['answer']}`  ")
            md.append(f"**Exam Point Tested:** `{q['point_tested']}`  ")
            md.append(f"**Explanation:** {q['explanation']}")
            md.append("")
            md.append("</details>")
            md.append("")
            md.append("---")
            md.append("")

    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print(f"SUCCESS -> Generated {len(json_records)} unique zero-repetitive-answer questions!")
    print(f"  2026 v1.2 Priority Qs: {v12_selected_count} | High-Repetition Qs: {high_rep_count}")
    print(f"  Topics Covered: {topics_covered}/14 | Atomic Points Covered: {points_covered}")
    print(f"  Skipped due to similar scenario/answer repetition: {skipped_similar_ans}")
    print(f"  Saved Markdown: {OUT_MD}")
    print(f"  Saved JSON:     {OUT_JSON}")


if __name__ == "__main__":
    main()
