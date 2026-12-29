# Лабораторная работа №11: отладка

Головнин Максим, группа ИТ-1. Вариант Closure_3.

## Файлы
- `buggy_closure_3.py` — исходный скрипт с багами
- `closure_3.py` — исправленный скрипт
- `REPORT_DEBUGGING.md` — отчёт об отладке
- `tests/` — автотесты

## Запуск
    python closure_3.py
    python -m pytest

## Отладка
VS Code: открыть `buggy_closure_3.py`, поставить точку останова слева от номера строки, нажать F5.
F10 — Step Over, F11 — Step Into.

Без IDE: `python -m pdb buggy_closure_3.py`, затем `b 70`, `c`, `p len(operations)`.
