import json
from utils.llm import ask_llm

# Scores at or above this threshold = PASS
PASS_THRESHOLD = 7.0

# Max characters per asset sent to judge (avoids blowing context window)
MAX_ASSET_CHARS = 1500


def _truncate(text: str, label: str, max_chars: int = MAX_ASSET_CHARS) -> str:
    """Trim long assets and append a note so the judge knows it was cut."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + f"\n... [TRUNCATED — {label} continued beyond {max_chars} chars]"


def _extract_json(raw: str) -> dict:
    """
    Robustly extract a JSON object from the model response.
    Handles markdown fences, leading/trailing text, etc.
    """
    cleaned = raw.strip()

    # Strip ```json ... ``` or ``` ... ``` fences
    if "```" in cleaned:
        parts = cleaned.split("```")
        for part in parts:
            part = part.strip()
            if part.startswith("json"):
                part = part[4:].strip()
            try:
                return json.loads(part)
            except json.JSONDecodeError:
                continue

    # Try parsing the whole response directly
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Last resort: find the first { ... } block
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1:
        try:
            return json.loads(cleaned[start:end + 1])
        except json.JSONDecodeError:
            pass

    return {}


def _compute_overall(data: dict) -> float:
    """Recompute overall as average of the 5 criteria scores (don't trust model math)."""
    keys = ["alignment_score", "consistency_score", "marketing_score",
            "clarity_score", "format_score"]
    scores = [data[k] for k in keys if isinstance(data.get(k), (int, float))]
    return round(sum(scores) / len(scores), 1) if scores else 0.0


def _print_report(data: dict):
    verdict = data.get("verdict", "UNKNOWN")
    icon = "✅" if verdict == "PASS" else "❌"

    print("\n" + "=" * 52)
    print("       📊  JUDGE AGENT — EVALUATION REPORT")
    print("=" * 52)
    print(f"  Alignment with Idea   : {data.get('alignment_score', 'N/A')}/10")
    print(f"  Consistency           : {data.get('consistency_score', 'N/A')}/10")
    print(f"  Marketing Persuasion  : {data.get('marketing_score', 'N/A')}/10")
    print(f"  Clarity & Structure   : {data.get('clarity_score', 'N/A')}/10")
    print(f"  Format Correctness    : {data.get('format_score', 'N/A')}/10")
    print("-" * 52)
    print(f"  Overall Score         : {data.get('overall_score', 'N/A')}/10")
    print(f"  Verdict               : {icon}  {verdict}")
    print("-" * 52)

    issues = data.get("issues", [])
    if issues:
        print("  ⚠️  Issues Found:")
        for issue in issues:
            print(f"     • {issue}")

    improvements = data.get("improvements", [])
    if improvements:
        print("  💡 Suggested Improvements:")
        for tip in improvements:
            print(f"     • {tip}")

    print("=" * 52)


def run_judge(idea: str, brief: str, strategy: str,
              carousel: str, landing: str, video: str) -> dict:
    """
    Evaluate all marketing assets as an LLM-as-a-Judge.

    Returns a parsed dict with scores, verdict, issues, and improvements.
    Also saves a JSON report to outputs/judge_report.json.
    """
    print("\n🧑‍⚖️ Running Judge Agent...")

    prompt = f"""
You are an expert AI evaluator acting as a strict marketing quality judge.

Evaluate whether the AI-generated marketing assets below are correct,
consistent, and high quality relative to the original product idea.

PRODUCT IDEA:
{idea}

CAMPAIGN BRIEF:
{_truncate(brief, "BRIEF")}

CAMPAIGN STRATEGY:
{_truncate(strategy, "STRATEGY")}

CAROUSEL:
{_truncate(carousel, "CAROUSEL")}

LANDING PAGE (excerpt):
{_truncate(landing, "LANDING PAGE")}

VIDEO SCRIPT:
{_truncate(video, "VIDEO SCRIPT")}

EVALUATION CRITERIA — score each 0 to 10:
1. alignment_score     — Does every asset match the original product idea?
2. consistency_score   — Are all assets consistent with each other (tone, messaging, audience)?
3. marketing_score     — Is the content persuasive and compelling to the target audience?
4. clarity_score       — Is the writing clear, structured, and easy to follow?
5. format_score        — Are all formats correct (carousel has 5 slides, HTML is valid, script has scenes, etc.)?

STRICT RULES:
- Return ONLY a valid JSON object. No markdown. No explanation outside the JSON.
- overall_score must be the average of the 5 scores above, rounded to 1 decimal.
- verdict must be "PASS" if overall_score >= {PASS_THRESHOLD}, else "FAIL".
- issues must be a list of specific problems found (empty list [] if none).
- improvements must be a list of concrete actionable fixes (empty list [] if none).

RETURN FORMAT:
{{
  "alignment_score": 0,
  "consistency_score": 0,
  "marketing_score": 0,
  "clarity_score": 0,
  "format_score": 0,
  "overall_score": 0.0,
  "verdict": "PASS or FAIL",
  "issues": ["..."],
  "improvements": ["..."]
}}
"""

    raw = ask_llm(prompt)
    data = _extract_json(raw)

    if not data:
        print("⚠️  Judge returned unparseable response. Storing raw output.")
        data = {
            "alignment_score": 0, "consistency_score": 0,
            "marketing_score": 0, "clarity_score": 0, "format_score": 0,
            "overall_score": 0.0, "verdict": "FAIL",
            "issues": ["Judge response could not be parsed as JSON."],
            "improvements": ["Check LLM output format."],
            "raw_response": raw,
        }
    else:
        # Recompute overall ourselves — don't trust the model's arithmetic
        data["overall_score"] = _compute_overall(data)
        # Enforce verdict based on threshold
        data["verdict"] = "PASS" if data["overall_score"] >= PASS_THRESHOLD else "FAIL"

    _print_report(data)

    print("✅ Judge Agent completed")
    return data  # saving is handled by main.py → outputs/evaluation.json