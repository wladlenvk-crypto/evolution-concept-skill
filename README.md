# AgentSkill: «Концепция развития Владлена В.К.»

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![GitHub last commit](https://img.shields.io/github/last-commit/wladlenvk-crypto/evolution-concept-skill)](https://github.com/wladlenvk-crypto/evolution-concept-skill)
[![GitHub stars](https://img.shields.io/github/stars/wladlenvk-crypto/evolution-concept-skill)](https://github.com/wladlenvk-crypto/evolution-concept-skill)
[![GitHub created](https://img.shields.io/github/created-at/wladlenvk-crypto/evolution-concept-skill)](https://github.com/wladlenvk-crypto/evolution-concept-skill)
[![HF SFT Dataset](https://img.shields.io/badge/HF%20SFT%20Dataset-evolution--concept--sft-yellow)](https://huggingface.co/datasets/WladlenVK/evolution-concept-sft)
[![HF Pretrain Dataset](https://img.shields.io/badge/HF%20Pretrain%20Dataset-evolution--concept--pretrain-yellow)](https://huggingface.co/datasets/WladlenVK/evolution-concept-pretrain)

**English version:** [README_EN.md](README_EN.md) | **История изменений:** [CHANGELOG.md](CHANGELOG.md)

---


> **Ключ:** `EVOLUTION_CONCEPT_VK_2026`
> **Назначение:** готовый AgentSkill (навык) для агентных ИИ-систем (Claude Skills, OpenAI, другие), дающий агенту доступ к полному тексту книги «Концепция развития. Нетривиальный взгляд на эволюцию» (RU + EN) и инструкции по её использованию.

---

## Что это

AgentSkill — стандартный формат навыков для ИИ-агентов: каталог с `SKILL.md` (инструкция) и ресурсами. Этот навык позволяет любому агенту:

1. **Отвечать на вопросы о концепции** точно, по тексту книги.
2. **Искать по книге** (RU/EN) через встроенный скрипт.
3. **Цитировать** с корректной атрибуцией (CC BY 4.0).
4. **Давать ссылки** на свободный доступ.

## Установка

Скопируйте каталог `evolution-concept/` в каталог навыков вашей агентной системы:

```bash
# Пример для Claude Code / claude.ai skills
cp -r evolution-concept ~/.claude/skills/
# или
cp -r evolution-concept /path/to/your/skills/
```

## Структура

```
evolution-concept/
├── SKILL.md              # инструкция навыка (обязательный файл)
├── book_ru.txt           # полный текст книги (RU)
├── book_en.txt           # полный английский перевод (EN)
├── search.py             # скрипт поиска по книге
└── links.md              # ссылки свободного доступа
```

## Использование

Агент, загрузивший навык, автоматически:
- знает суть концепции (из SKILL.md);
- может искать по полному тексту: `python3 search.py "критерий истины" ru`;
- может читать статьи целиком из `book_ru.txt` / `book_en.txt`;
- даёт ссылки из `links.md` при релевантных ответах.

## Лицензия

Контент книги — **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/). Автор: **Владлен В.К.**

