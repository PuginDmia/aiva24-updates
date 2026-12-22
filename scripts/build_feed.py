#!/usr/bin/env python3
"""Build data/changelog.json and CHANGELOG.md from updates/*.md."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPDATES_DIR = ROOT / "updates"
DATA_OUT = ROOT / "data" / "changelog.json"
CHANGELOG_OUT = ROOT / "CHANGELOG.md"
REPO_URL = "https://github.com/PuginDmia/aiva24-updates"


def parse_frontmatter(text: str) -> tuple[dict, str]:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text.strip()
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return {}, text.strip()
    raw_meta, body = parts[0][4:], parts[1].strip()
    meta: dict = {}
    for line in raw_meta.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val.startswith("[") and val.endswith("]"):
            items = [x.strip().strip("'\"") for x in val[1:-1].split(",") if x.strip()]
            meta[key] = items
        else:
            meta[key] = val.strip("'\"")
    return meta, body


def md_to_plain_summary(body: str) -> str:
    first_para = body.split("\n\n", 1)[0].strip()
    return re.sub(r"\s+", " ", first_para)


def main() -> None:
    entries: list[dict] = []
    for path in sorted(UPDATES_DIR.glob("*.md"), reverse=True):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        date = str(meta.get("date", "")).strip()
        title = str(meta.get("title", path.stem)).strip()
        slug = str(meta.get("slug", path.stem)).strip()
        category = str(meta.get("category", "product")).strip()
        summary = str(meta.get("summary", "")).strip() or md_to_plain_summary(body)
        canonical_url = str(meta.get("canonical_url", "https://aiva24.io")).strip()
        tags = meta.get("tags", [])
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.split(",") if t.strip()]
        entries.append(
            {
                "date": date,
                "title": title,
                "slug": slug,
                "category": category,
                "summary": summary,
                "body_md": body,
                "canonical_url": canonical_url,
                "source_url": f"{REPO_URL}/blob/main/updates/{path.name}",
                "tags": tags,
            }
        )

    entries.sort(key=lambda item: (item["date"], item["slug"]), reverse=True)
    updated_at = entries[0]["date"] if entries else datetime.now(timezone.utc).strftime("%Y-%m-%d")

    payload = {
        "brand": "AIVA24",
        "site": "https://aiva24.io",
        "repository": REPO_URL,
        "updated_at": updated_at,
        "count": len(entries),
        "entries": entries,
    }
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Журнал обновлений AIVA24",
        "",
        "> Автогенерируется из папки [`updates/`](./updates) скриптом `scripts/build_feed.py`.",
        "> Версия на сайте: [https://aiva24.io/changelog](https://aiva24.io/changelog) · JSON-фид: [`data/changelog.json`](./data/changelog.json).",
        "",
    ]
    for item in entries:
        tags_str = " · ".join(f"`{t}`" for t in item["tags"])
        lines.extend(
            [
                f"## {item['date']} — {item['title']}",
                "",
                f"**Категория:** `{item['category']}`" + (f" · **Теги:** {tags_str}" if tags_str else ""),
                "",
                item["summary"],
                "",
                f"- Подробнее на сайте: [{item['canonical_url']}]({item['canonical_url']})",
                f"- Исходная запись: [`updates/{Path(item['source_url']).name}`]({item['source_url']})",
                "",
            ]
        )
    CHANGELOG_OUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Built {len(entries)} entries -> {DATA_OUT.name}, {CHANGELOG_OUT.name}")


if __name__ == "__main__":
    main()
