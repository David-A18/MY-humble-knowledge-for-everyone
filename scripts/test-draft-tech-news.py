"""Exercise discovery-only summaries and draft navigation with synthetic releases."""

import json
import os
from pathlib import Path
import runpy
import sys
import tempfile
from datetime import timezone
from unittest.mock import patch

import yaml


def main():
    scripts = Path(__file__).resolve().parent
    collector = runpy.run_path(str(scripts / "draft-tech-news.py"))["main"]
    catalog = runpy.run_path(str(scripts / "build-knowledge-catalog.py"))
    candidate = {
        "repo": "vercel-labs/skills",
        "tag": "v0.0.0-fixture",
        "name": "Skills",
        "published": "2026-12-22T10:00:00Z",
        "tags": ["agent-skills"],
        "url": "https://github.com/vercel-labs/skills/releases/tag/v0.0.0-fixture",
        "commit": "https://github.com/vercel-labs/skills/commit/" + "0" * 40,
    }
    draft = {
        "change": "Synthetic release change for the renderer fixture.",
        "impact": "Synthetic reader impact for the renderer fixture.",
        "next_step": "Inspect the indexed Markdown created by the fixture.",
    }
    original = Path.cwd()
    with tempfile.TemporaryDirectory() as directory:
        os.chdir(directory)
        try:
            Path("generated").mkdir()
            Path("generated/knowledge-catalog.json").write_text('{"concepts":[]}', encoding="utf-8")
            root = Path("knowledge/news")
            root.mkdir(parents=True)
            index = root / "index.md"
            index.write_text("# News\n", encoding="utf-8")
            summary = Path("summary")
            environment = {
                "GH_TOKEN": "fixture",
                "OPENAI_API_KEY": "fixture",
                "GITHUB_STEP_SUMMARY": str(summary),
            }
            replacements = {
                "collect": lambda *_: [candidate],
                "select": lambda *_: [(candidate, draft)],
                "ZoneInfo": lambda _: timezone.utc,
            }
            with patch.dict(os.environ, environment), patch.dict(collector.__globals__, replacements):
                with patch.object(sys, "argv", ["draft-tech-news.py", "--discover-only"]):
                    collector()
                assert list(root.rglob("*.md")) == [index]

                with patch.object(sys, "argv", ["draft-tech-news.py"]):
                    collector()

            [brief] = root.glob("*/*/vercel-labs-skills-*.md")
            metadata = yaml.safe_load(brief.read_text(encoding="utf-8").split("---", 2)[1])
            assert metadata["status"] == "draft"
            assert [source["resource"] for source in metadata["sources"]] == [
                candidate["url"], candidate["commit"]
            ]
            assert brief.name in (brief.parent / "index.md").read_text(encoding="utf-8")
            year_index = brief.parent.parent / "index.md"
            assert f"{brief.parent.name}/index.md" in year_index.read_text(encoding="utf-8")
            assert "#upstream-release-briefs" in index.read_text(encoding="utf-8")
            assert summary.read_text(encoding="utf-8").count("Corroborated candidates: 1") == 2

            catalog_path = Path("generated/knowledge-catalog.json")
            generated = catalog["build_catalog"](Path("knowledge"))
            [entry] = generated["concepts"]
            assert entry["path"] == brief.as_posix()
            assert entry["type"] == "News Brief" and entry["status"] == "draft"
            assert entry["source_ids"] == ["release", "tagged-commit"]
            catalog_path.write_text(json.dumps(generated), encoding="utf-8")

            def check_deduplication(_now, _token, known):
                assert candidate["url"] in known
                assert candidate["commit"] in known
                return []

            replacements["collect"] = check_deduplication
            with patch.dict(os.environ, environment), patch.dict(collector.__globals__, replacements):
                with patch.object(sys, "argv", ["draft-tech-news.py"]):
                    collector()
            assert list(root.glob("*/*/vercel-labs-skills-*.md")) == [brief]
        finally:
            os.chdir(original)


if __name__ == "__main__":
    main()
