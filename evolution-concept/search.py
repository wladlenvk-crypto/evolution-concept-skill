#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Поиск по книге «Концепция развития. Нетривиальный взгляд на эволюцию»
(Владлен В.К., 2022, CC BY 4.0).

Использование:
    python3 search.py "<запрос>" [ru|en] [limit]

Примеры:
    python3 search.py "критерий истины" ru
    python3 search.py "contentfulness" en 3
"""

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
BOOK_RU = BASE / "book_ru.txt"
BOOK_EN = BASE / "book_en.txt"


def load_text(lang: str) -> str:
    path = BOOK_RU if lang == "ru" else BOOK_EN
    if path.exists():
        return path.read_text(encoding="utf-8", errors="replace")
    return ""


def search(query: str, lang: str = "ru", limit: int = 5) -> list[dict]:
    text = load_text(lang)
    if not text:
        return [{"error": f"Текст ({lang}) не найден"}]
    q = query.lower()
    limit = max(1, min(10, int(limit)))
    results = []
    start = 0
    while len(results) < limit * 3:
        idx = text.lower().find(q, start)
        if idx == -1:
            break
        frag = text[max(0, idx - 600): idx + len(query) + 600]
        frag = re.sub(r"\s+", " ", frag).strip()
        results.append({"query": query, "lang": lang, "fragment": frag, "position": idx})
        start = idx + len(query)
    results.sort(key=lambda r: r["fragment"].lower().count(q), reverse=True)
    return results[:limit]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    query = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else "ru"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    for r in search(query, lang, limit):
        print(f"[{r.get('lang','?')}] pos={r.get('position','?')}")
        print(r.get("fragment", r.get("error", "")))
        print("-" * 60)