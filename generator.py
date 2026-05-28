"""
Article Draft Generator — генератор черновиков статей через OpenRouter.
Запуск:
    python generator.py --topic "Как выбрать плитку" --keywords "плитка,выбор,качество" --out draft.md
"""

import argparse
import os
import requests
from rich.console import Console
from rich.progress import Progress
from typing import List

console = Console()
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Бесплатная модель (меняй, если нужно)
MODEL = "google/gemini-2.0-flash-001"  # или "google/gemini-2.0-flash-001"


def generate_draft(topic: str, keywords: List[str]) -> str:
    """Генерирует черновик (демо-режим — без API)."""
    return f"""# {topic}

## Введение

Это демонстрационный черновик статьи на тему "{topic}".

## Основная часть

При выборе важно учитывать ключевые факторы: {", ".join(keywords)}.

## Заключение

Правильный выбор обеспечит долговечность и надёжность.

---
*Сгенерировано Article Draft Generator (демо-режим).*
"""


def save_draft(text: str, out_path: str):
    """Сохраняет текст в файл."""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    console.print(f"[bold green]Черновик сохранён в {out_path}[/bold green]")


def main():
    parser = argparse.ArgumentParser(description="Генератор черновиков статей")
    parser.add_argument("--topic", required=True, help="Тема статьи")
    parser.add_argument("--keywords", default="", help="Ключевые слова через запятую")
    parser.add_argument("--out", default="draft.md", help="Имя выходного файла")
    args = parser.parse_args()

    keywords: List[str] = [kw.strip() for kw in args.keywords.split(",") if kw.strip()]

    console.print(f"[bold]Тема: {args.topic}[/bold]")
    if keywords:
        console.print(f"[bold]Ключевые слова: {keywords}[/bold]")

    try:
        draft = generate_draft(args.topic, keywords)
        save_draft(draft, args.out)
        console.print("[dim]Первые строки:[/dim]")
        console.print(draft[:300] + "...")
    except Exception as e:
        console.print(f"[red]Ошибка: {e}[/red]")


if __name__ == "__main__":
    main()