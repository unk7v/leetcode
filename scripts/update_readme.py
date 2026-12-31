from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
README_FILE = ROOT / "README.md"
IGNORED_DIRS = {".git", ".github", ".vscode", "scripts", "build"}

# India Standard Time, UTC+05:30
IST = timezone(timedelta(hours=5, minutes=30), name="IST")

FIELD_RE = re.compile(
    r"^\s*//\s*(Problem|Difficulty|Topics|LeetCode|Solved)\s*:\s*(.*?)\s*$",
    re.IGNORECASE | re.MULTILINE,
)

VALID_DIFFICULTIES = {"Easy", "Medium", "Hard"}


def read_solution(path):
    """Read problem details from a C++ file's // metadata comments."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Warning: could not read {path}: {error}")
        return None

    fields = {
        match.group(1).casefold(): match.group(2).strip()
        for match in FIELD_RE.finditer(text)
    }

    required = ("problem", "difficulty", "topics", "solved")
    missing = [key for key in required if not fields.get(key)]

    if missing:
        print(f"Skipping {path}: missing metadata: {', '.join(missing)}")
        return None

    difficulty = fields["difficulty"].capitalize()
    if difficulty not in VALID_DIFFICULTIES:
        print(f"Skipping {path}: difficulty must be Easy, Medium, or Hard.")
        return None

    topics = []
    seen_topics = set()

    for topic in fields["topics"].split(","):
        topic = topic.strip()
        if topic and topic.casefold() not in seen_topics:
            topics.append(topic)
            seen_topics.add(topic.casefold())

    if not topics:
        print(f"Skipping {path}: add at least one topic.")
        return None

    try:
        solved_date = date.fromisoformat(fields["solved"])
    except ValueError:
        print(f"Skipping {path}: use YYYY-MM-DD for the Solved date.")
        return None

    leetcode_url = fields.get("leetcode", "")
    if leetcode_url:
        parsed_url = urlsplit(leetcode_url)
        valid_host = parsed_url.netloc.lower() in {
            "leetcode.com",
            "www.leetcode.com",
        }

        if parsed_url.scheme != "https" or not valid_host:
            print(f"Warning: ignoring invalid LeetCode URL in {path}.")
            leetcode_url = ""

    return {
        "problem": fields["problem"],
        "difficulty": difficulty,
        "topics": topics,
        "leetcode_url": leetcode_url,
        "solved": solved_date,
        "relative_path": path.relative_to(ROOT).as_posix(),
    }


def collect_problems():
    problems = []

    for path in sorted(ROOT.rglob("*.cpp")):
        rel_parts = path.relative_to(ROOT).parts[:-1]
        if any(part.startswith(".") or part in IGNORED_DIRS for part in rel_parts):
            continue

        problem = read_solution(path)
        if problem is not None:
            problems.append(problem)

    return sorted(
        problems,
        key=lambda item: (item["solved"], item["problem"].casefold()),
        reverse=True,
    )


def render_stats(problems, now):
    counts = Counter(problem["difficulty"] for problem in problems)
    today = now.date()
    solved_today = sum(1 for problem in problems if problem["solved"] == today)

    return f"""
<p align="center"><sub>Last updated: {now.strftime("%Y-%m-%d %H:%M")} IST</sub></p>

<table>
  <thead>
    <tr>
      <th align="center">Total Solved</th>
      <th align="center">🟢 Easy</th>
      <th align="center">🟡 Medium</th>
      <th align="center">🔴 Hard</th>
      <th align="center">Solved Today</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><b>{len(problems)}</b></td>
      <td align="center">{counts["Easy"]}</td>
      <td align="center">{counts["Medium"]}</td>
      <td align="center">{counts["Hard"]}</td>
      <td align="center"><b>{solved_today}</b></td>
    </tr>
  </tbody>
</table>

<p align="center"><sub>Today's count uses the Solved date in each solution file.</sub></p>
""".strip()


def render_topics(problems):
    topic_counts = Counter()
    topic_names = {}

    for problem in problems:
        for topic in problem["topics"]:
            key = topic.casefold()
            topic_counts[key] += 1
            topic_names.setdefault(key, topic)

    if not topic_counts:
        rows = '<tr><td colspan="2">No tracked topics yet.</td></tr>'
    else:
        ordered_topics = sorted(
            topic_counts,
            key=lambda key: (-topic_counts[key], topic_names[key].casefold()),
        )
        rows = "\n".join(
            f"<tr><td>{escape(topic_names[key])}</td>"
            f'<td align="center">{topic_counts[key]}</td></tr>'
            for key in ordered_topics
        )

    return f"""
<table>
  <thead>
    <tr>
      <th align="left">Topic</th>
      <th align="center">Problems</th>
    </tr>
  </thead>
  <tbody>
    {rows}
  </tbody>
</table>
""".strip()


def render_problems(problems):
    if not problems:
        rows = '<tr><td colspan="6">No valid solution files found yet.</td></tr>'
    else:
        rendered_rows = []

        for number, problem in enumerate(problems, start=1):
            name = escape(problem["problem"])

            if problem["leetcode_url"]:
                name = (
                    f'<a href="{escape(problem["leetcode_url"], quote=True)}">'
                    f"{name}</a>"
                )

            source_path = quote(problem["relative_path"], safe="/-._")
            source_link = (
                f'<a href="{escape(source_path, quote=True)}">View code</a>'
            )

            difficulty_label = {
                "Easy": "🟢 Easy",
                "Medium": "🟡 Medium",
                "Hard": "🔴 Hard",
            }[problem["difficulty"]]

            topics = escape(", ".join(problem["topics"]))

            rendered_rows.append(
                f"<tr>"
                f'<td align="center">{number}</td>'
                f"<td>{name}</td>"
                f'<td align="center">{difficulty_label}</td>'
                f"<td>{topics}</td>"
                f'<td align="center">{problem["solved"].isoformat()}</td>'
                f'<td align="center">{source_link}</td>'
                f"</tr>"
            )

        rows = "\n".join(rendered_rows)

    return f"""
<table>
  <thead>
    <tr>
      <th align="center">#</th>
      <th align="left">Problem</th>
      <th align="center">Difficulty</th>
      <th align="left">Topics</th>
      <th align="center">Solved</th>
      <th align="center">Solution</th>
    </tr>
  </thead>
  <tbody>
    {rows}
  </tbody>
</table>
""".strip()


def replace_section(text, start_marker, end_marker, new_content):
    if text.count(start_marker) != 1 or text.count(end_marker) != 1:
        raise ValueError(
            f"README must contain exactly one {start_marker} and {end_marker}."
        )

    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker, start)

    if end < start:
        raise ValueError(f"Incorrect order of markers: {start_marker}")

    return text[:start] + "\n" + new_content.strip() + "\n" + text[end:]


def main():
    if not README_FILE.exists():
        raise FileNotFoundError("README.md was not found.")

    problems = collect_problems()
    now = datetime.now(IST)
    readme = README_FILE.read_text(encoding="utf-8")

    readme = replace_section(
        readme,
        "<!-- AUTO_STATS_START -->",
        "<!-- AUTO_STATS_END -->",
        render_stats(problems, now),
    )
    readme = replace_section(
        readme,
        "<!-- AUTO_TOPICS_START -->",
        "<!-- AUTO_TOPICS_END -->",
        render_topics(problems),
    )
    readme = replace_section(
        readme,
        "<!-- AUTO_PROBLEMS_START -->",
        "<!-- AUTO_PROBLEMS_END -->",
        render_problems(problems),
    )

    README_FILE.write_text(readme, encoding="utf-8")
    print(f"Updated README with {len(problems)} tracked problem(s).")


if __name__ == "__main__":
    main()