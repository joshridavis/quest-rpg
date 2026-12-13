"""Posts a mentor review on a pull request and sets the mentor-review status. Run by .github/workflows/review.yml."""
import json
import os
import subprocess
from pathlib import Path

import anthropic

MODEL = "claude-opus-5-5"
REVIEW_HEADER = "## Mentor review"
APPROVED_LINE = "Verdict: READY TO MERGE"
STATUS_NAME = "mentor-review"
RULES_FILE = Path(".github/review-rules.md")
MAX_DIFF_CHARS = 60_000


def gh(*args: str) -> str:
    """Runs a GitHub CLI command and returns what it prints."""
    result = subprocess.run(["gh", *args], capture_output=True, text=True, check=True)
    return result.stdout


def describe_checks(rollup: list) -> str:
    lines = []
    for check in rollup or []:
        name = check.get("name") or check.get("context") or "check"
        if name == STATUS_NAME:
            continue
        state = check.get("conclusion") or check.get("state") or check.get("status") or "unknown"
        lines.append(f"- {name}: {state}")
    return "\n".join(lines) or "No checks reported yet."


def build_prompt(info: dict, diff: str, earlier: list, round_number: int) -> str:
    if len(diff) > MAX_DIFF_CHARS:
        diff = diff[:MAX_DIFF_CHARS] + "\n[The diff was cut here because it is too long.]"
    earlier_text = "\n\n---\n\n".join(earlier) or "None. This is the first review."
    return f"""This is review round {round_number}.

PR title: {info["title"]}

PR description (holds the version's "Done when" lines):
{info.get("body") or "(empty)"}

CI checks:
{describe_checks(info.get("statusCheckRollup"))}

Your earlier reviews on this PR:
{earlier_text}

The diff:
<diff>
{diff}
</diff>

Write the review comment now, following the rules and the format exactly. Reply with the comment only."""


def set_status(sha: str, approved: bool) -> None:
    """Marks the commit green only when the reviewer approved it. main needs this to merge."""
    gh(
        "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/statuses/{sha}",
        "-f", "state=" + ("success" if approved else "failure"),
        "-f", f"context={STATUS_NAME}",
        "-f", "description=" + ("Ready to merge" if approved else "Fix the review items, push, then comment /review"),
    )


def main() -> None:
    pr_number = os.environ["PR_NUMBER"]
    info = json.loads(gh("pr", "view", pr_number, "--json", "title,body,comments,statusCheckRollup,headRefOid"))
    diff = gh("pr", "diff", pr_number)
    earlier = [c["body"] for c in info["comments"] if c["body"].startswith(REVIEW_HEADER)]
    round_number = len(earlier) + 1

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "high"},
        system=RULES_FILE.read_text(encoding="utf-8"),
        messages=[{"role": "user", "content": build_prompt(info, diff, earlier, round_number)}],
    )

    if response.stop_reason == "refusal":
        review = "The reviewer declined to review this one. Comment /review to try again."
    else:
        review = "".join(block.text for block in response.content if block.type == "text").strip()
    if not review.startswith(REVIEW_HEADER):
        review = f"{REVIEW_HEADER}, round {round_number}\n\n{review}"

    gh("pr", "comment", pr_number, "--body", review)
    set_status(info["headRefOid"], APPROVED_LINE in review)
    print(f"Posted round {round_number}. Tokens in: {response.usage.input_tokens}, out: {response.usage.output_tokens}")


if __name__ == "__main__":
    main()