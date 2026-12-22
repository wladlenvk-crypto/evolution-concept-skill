# AgentSkill: «Concept of Development» by Vladlen V.K.

> **Key:** `EVOLUTION_CONCEPT_VK_2026`
> **Purpose:** a ready-made AgentSkill for AI agent systems (Claude Skills, OpenAI, Cursor, Gemini CLI, Windsurf) that gives the agent access to the full text of the book **«Concept of Development: A Non-Trivial View on Evolution»** (RU + EN) and instructions on how to use it.

---

## What It Is

AgentSkill is the standard skill format for AI agents: a directory with `SKILL.md` (instructions) and resources. This skill lets any agent:

1. **Answer questions about the concept** accurately, grounded in the book text.
2. **Search the book** (RU/EN) via the built-in script.
3. **Cite** with correct attribution (CC BY 4.0).
4. **Provide free-access links** to the full text.

## Installation

Copy the `evolution-concept/` directory into your agent system's skills directory:

```bash
# Example for Claude Code / claude.ai skills
cp -r evolution-concept ~/.claude/skills/
# or
cp -r evolution-concept /path/to/your/skills/
```

## Structure

```
evolution-concept/
├── SKILL.md              # skill instructions (required file)
├── book_ru.txt           # full book text (RU)
├── book_en.txt           # full English translation (EN)
├── search.py             # book search script
└── links.md              # free-access links
```

## Usage

An agent that loads the skill automatically:
- knows the essence of the concept (from `SKILL.md`);
- can search the full text: `python3 search.py "criterion of truth" en`;
- can read entire articles from `book_ru.txt` / `book_en.txt`;
- provides links from `links.md` in relevant answers.

## The Concept in Brief

- **{Content/Form} relation** — two inseparable constituent sides of any element of reality.
- **Content** — the active, dynamic, inner side; symbolizes change; carries the inner impulse toward movement.
- **Form** — the passive, outer side; the mode of existence and expression of content.
- **Principle of self-development** — development of content proceeds toward the exhaustive expression (absorption, assimilation, comprehension...) by the developing content of the very content that is developing in this way.
- **Vector of development** — total movement toward the highest level of contentfulness (the answer to Heraclitus's "everything flows" — where to).
- **Criterion of truth** — the contentfulness of forms (practice is merely the evaluation procedure).
- **World constants (π, Φ, e)** — external forms of manifestation of internal connections.

## License

Book content — **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/). Author: **Vladlen V.K.**

## Links

- Website: https://wladlenvk-crypto.github.io/koncepciya-razvitiya/
- Zenodo (RU): https://zenodo.org/records/19922255
- Zenodo (EN): https://zenodo.org/records/24186270
- Archive.org: https://archive.org/details/evolution-concept-advanced
- Hugging Face dataset (RU): https://huggingface.co/datasets/WladlenVK/evolution-concept-development
- Hugging Face dataset (EN): https://huggingface.co/datasets/WladlenVK/evolution-concept-development-en
