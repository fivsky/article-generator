# Article Draft Generator

Генератор черновиков статей через OpenRouter / DeepSeek API.

## Возможности
- Генерация статьи по теме и ключевым словам
- Поддержка OpenRouter (любые LLM) и DeepSeek
- Цветной прогресс-бар в терминале (rich)
- Сохранение результата в Markdown-файл
- Демо-режим без API-ключа

## Установка

pip install -r requirements.txt

## Использование

python generator.py --topic "Тема" --keywords "ключ1,ключ2" --out draft.md

## Примечание
Для работы с LLM укажите API-ключ в переменной окружения или в коде.
Без ключа работает демо-режим.