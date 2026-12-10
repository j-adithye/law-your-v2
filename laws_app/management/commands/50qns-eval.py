"""
    python manage.py run_eval                  # dev split, retrieval + answers
    python manage.py run_eval --split test     # held-out questions (do this once, at the end)
    python manage.py run_eval --split all
    python manage.py run_eval --retrieval-only # skip the LLM, only check retrieval
    python manage.py run_eval --limit 5        # quick smoke test
"""
import json
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from laws_app.search import retrieve

from laws_app.generation import get_answer



def cell(value):
    """Make a value safe to put inside a markdown table cell."""
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def fmt(nums):
    return ", ".join(str(n) for n in nums) if nums else "-"


class Command(BaseCommand):
    help = "Run the evaluation question set and write a markdown report."

    def add_arguments(self, parser):
        base = Path(settings.BASE_DIR) / "eval"
        parser.add_argument("--questions", default=str(base / "50-questions.json"))
        parser.add_argument("--output", default=str(base / "50qn-results.md"))
        parser.add_argument("--split", choices=["dev", "test", "all"], default="dev")
        parser.add_argument("--top-n", type=int, default=5)
        # 15 requests/min = one every 4 seconds
        parser.add_argument("--delay", type=float, default=4.0,
                            help="seconds to wait between questions (default 4 = 15/min)")
        parser.add_argument("--retrieval-only", action="store_true")
        parser.add_argument("--limit", type=int, default=None)

    def handle(self, *args, **opts):
        qpath = Path(opts["questions"])
        if not qpath.exists():
            raise CommandError(f"Questions file not found: {qpath}")

        questions = json.loads(qpath.read_text(encoding="utf-8"))
        if opts["split"] != "all":
            questions = [q for q in questions if q.get("split") == opts["split"]]
        if opts["limit"]:
            questions = questions[: opts["limit"]]

        rows = []
        total = len(questions)
        for i, q in enumerate(questions, start=1):
            self.stdout.write(f"[{i}/{total}] {q['id']}: {q['question']}")
            rows.append(self.evaluate_one(q, opts))
            if i < total:
                time.sleep(opts["delay"])

        out = Path(opts["output"])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(self.build_report(rows, opts), encoding="utf-8")
        out.with_suffix(".json").write_text(
            json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        self.stdout.write(self.style.SUCCESS(f"Wrote {out} and {out.with_suffix('.json')}"))

    # ------------------------------------------------------------------ one question
    def evaluate_one(self, q, opts):
        expected = q["expected_sections"]
        row = {
            "id": q["id"], "type": q["type"], "question": q["question"],
            "expected": expected, "retrieved": [], "hit": None, "rank": None,
            "found": None, "citations": [], "answer": "",
            "answer_ok": None, "grounded": None, "error": None,
        }

        # --- retrieval
        try:
            results = retrieve(q["question"], top_n=opts["top_n"])
            row["retrieved"] = [s.number for s in results]
        except Exception as e:  # keep going, record the failure
            row["error"] = f"retrieval: {e}"
            return row

        if expected:
            row["hit"] = bool(set(expected) & set(row["retrieved"]))
            for pos, num in enumerate(row["retrieved"], start=1):
                if num in expected:
                    row["rank"] = pos
                    break

        if opts["retrieval_only"]:
            return row

        # --- answer
        try:
            ans = get_answer(q["question"])
        except Exception as e:
            row["error"] = f"answer: {e}"
            return row

        row["found"] = bool(ans.get("found"))
        row["citations"] = ans.get("citations") or []
        row["answer"] = ans.get("answer") or ""

        if expected:
            # good = it said it found something AND cited at least one correct section
            row["answer_ok"] = row["found"] and bool(set(row["citations"]) & set(expected))
        else:
            # should-not-find: good = it said it found nothing
            row["answer_ok"] = not row["found"]

        # every cited section should have been in the retrieved context
        if row["citations"]:
            row["grounded"] = all(c in row["retrieved"] for c in row["citations"])

        return row

    # ------------------------------------------------------------------ report
    def build_report(self, rows, opts):
        lines = []
        lines.append("# BNS RAG Evaluation Results\n")
        lines.append(f"- Run: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"- Split: {opts['split']}  |  Questions: {len(rows)}  |  top_n: {opts['top_n']}")
        lines.append(f"- Mode: {'retrieval only' if opts['retrieval_only'] else 'retrieval + answer'}\n")

        # summary
        lines.append("## Summary\n")
        lines.append("| Type | Questions | Hit@N | MRR | Answer OK | Citations grounded |")
        lines.append("|---|---|---|---|---|---|")

        by_type = defaultdict(list)
        for r in rows:
            by_type[r["type"]].append(r)
        groups = list(by_type.items()) + [("ALL", rows)]

        for name, group in groups:
            with_exp = [r for r in group if r["expected"] and not r["error"]]
            hit = f"{sum(r['hit'] for r in with_exp)}/{len(with_exp)}" if with_exp else "n/a"
            mrr = (f"{sum(1 / r['rank'] if r['rank'] else 0 for r in with_exp) / len(with_exp):.2f}"
                   if with_exp else "n/a")
            graded = [r for r in group if r["answer_ok"] is not None]
            ans = f"{sum(r['answer_ok'] for r in graded)}/{len(graded)}" if graded else "n/a"
            cited = [r for r in group if r["grounded"] is not None]
            grd = f"{sum(r['grounded'] for r in cited)}/{len(cited)}" if cited else "n/a"
            lines.append(f"| {name} | {len(group)} | {hit} | {mrr} | {ans} | {grd} |")

        lines.append("\nFor `none` questions, \"Answer OK\" means the model said it found nothing.\n")

        # detail table
        lines.append("## Per question\n")
        lines.append("| ID | Type | Question | Expected | Retrieved | Hit | Found | Cited | Answer OK |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            def mark(v):
                return "-" if v is None else ("True" if v else "False")
            if r["error"]:
                lines.append(f"| {r['id']} | {r['type']} | {cell(r['question'])} | "
                             f"{fmt(r['expected'])} | ERROR: {cell(r['error'])} | | | | |")
                continue
            found = "-" if r["found"] is None else ("yes" if r["found"] else "no")
            lines.append(
                f"| {r['id']} | {r['type']} | {cell(r['question'])} | {fmt(r['expected'])} | "
                f"{fmt(r['retrieved'])} | {mark(r['hit'])} | {found} | {fmt(r['citations'])} | "
                f"{mark(r['answer_ok'])} |"
            )

        # failures to look at
        bad = [r for r in rows if r["error"] or r["hit"] is False or r["answer_ok"] is False]
        if bad:
            lines.append("\n## Failures to look at\n")
            for r in bad:
                lines.append(f"**{r['id']}** - {r['question']}")
                lines.append(f"- expected {fmt(r['expected'])}, retrieved {fmt(r['retrieved'])}, "
                             f"cited {fmt(r['citations'])}")
                if r["answer"]:
                    lines.append(f"- answer: {cell(r['answer'][:300])}")
                lines.append("")

        return "\n".join(lines) + "\n"