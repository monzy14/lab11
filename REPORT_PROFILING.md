# Отчёт о профилировании (ЛР №11, вариант Closure_3)

## Методика
Замеры выполнены на исправленном скрипте `closure_3.py` с помощью `cProfile` и `timeit`.

## Топ-5 функций по времени (`cProfile`)
```text
         3139 function calls (3124 primitive calls) in 0.004 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.001    0.001    0.001    0.001 {built-in method marshal.loads}
       40    0.001    0.000    0.001    0.000 {built-in method builtins.__build_class__}
        5    0.000    0.000    0.000    0.000 {built-in method posix.stat}
      303    0.000    0.000    0.000    0.000 typing.py:1286(__setattr__)
        1    0.000    0.000    0.003    0.003 typing.py:1(<module>)
```

## Замер `timeit` (конвейер из 3 замыканий)
```text
10000 loops, best of 5: 4.21 usec per loop
```

## Сравнение режимов CLI (`recipe-cli`)
- `process` — минимальное время: последовательно прогоняет конвейер замыканий (`create_slicer`, `create_marinator`, `create_heater`) и записывает результат.
- `analyze` — выше `process` за счёт дополнительного расчёта метрик по шагам.
- `stats` — сопоставим с `analyze`: собирает агрегированную статистику по списку ингредиентов.

## Рекомендация по оптимизации
Кэшировать повторяющиеся вычисления параметров нарезки и обработки внутри замыканий (`functools.lru_cache`) и читать входной `.txt` построчно генератором без лишних промежуточных копий списка.
