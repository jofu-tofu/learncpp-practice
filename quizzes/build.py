"""Build the offline quiz page from the chapter Markdown files (Python 3)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def parse_chapter(path):
    blocks = re.split(r"^## ", path.read_text(encoding="utf-8").strip(), flags=re.M)
    heading = blocks.pop(0).strip()
    if not heading.startswith("# ") or not blocks:
        raise ValueError("Expected a chapter title and at least one question")
    questions = []
    for number, block in enumerate(blocks, 1):
        prompt, _, rest = block.partition("\n")
        body, separator, explanation = rest.partition("\nExplanation: ")
        choices = []
        answers = []
        code = []
        in_code = False
        for line in body.splitlines():
            if line.startswith(chr(96) * 3):
                in_code = not in_code
            elif in_code:
                code.append(line)
            elif line.strip():
                match = re.fullmatch(r"- \[([ x])\] (.+)", line)
                if not match:
                    raise ValueError(f"Question {number}: unexpected line {line!r}")
                if match[1] == "x":
                    answers.append(len(choices))
                choices.append(match[2])
        if (in_code or not prompt.strip() or not separator or not explanation.strip()
                or len(answers) != 1 or len(set(choices)) != len(choices) or len(choices) < 2):
            raise ValueError(f"Question {number}: check the choices, code fence, and explanation")
        questions.append(dict(prompt=prompt, code="\n".join(code), choices=choices,
                              answer=answers[0], explanation=explanation.strip()))
    return dict(id=path.stem, title=heading[2:], questions=questions)


def main():
    # Keep the browser menu in the same order as the course index.
    chapter_ids = sorted(p.stem for p in (ROOT / "questions").glob("*.md"))
    for extra, after in [("O", "06"), ("F", "11")]:
        if extra in chapter_ids and after in chapter_ids:
            chapter_ids.remove(extra)
            chapter_ids.insert(chapter_ids.index(after) + 1, extra)
    chapters = []
    for chapter_id in chapter_ids:
        path = ROOT / "questions" / f"{chapter_id}.md"
        try:
            chapters.append(parse_chapter(path))
        except ValueError as error:
            raise SystemExit(f"{path.name}: {error}") from error
    if not chapters:
        raise SystemExit("No chapters found in questions/")
    data = json.dumps(chapters, ensure_ascii=False).replace("<", r"\u003c")
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    (ROOT / "index.html").write_text(page.replace("/*QUIZ_DATA*/[]", data), encoding="utf-8")
    print(f"Built {len(chapters)} quizzes with {sum(len(c['questions']) for c in chapters)} questions.")


if __name__ == "__main__":
    main()
