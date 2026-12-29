"""Тесты: проверяют, что все 7 багов исправлены."""
from closure_3 import (CookingPipeline, Recipe, create_heater,
                       create_marinator, create_pipeline, create_slicer)


def test_slicer():
    assert create_slicer(2.0)(["лук"]) == ["лук_sliced_2.0mm"]


def test_marinator():
    assert create_marinator("соус")(["a", "b"]) == ["a_in_соус", "b_in_соус"]


def test_heater():
    assert create_heater(180)(["лук"]) == ["лук_heated_180C"]


def test_pipeline_order():
    pipeline = create_pipeline([create_slicer(2.0), create_heater(180)])
    assert pipeline(["лук"]) == ["лук_sliced_2.0mm_heated_180C"]


def test_history_independent():
    first, second = Recipe(["лук"]), Recipe(["лук"])
    first(create_slicer(2.0))
    assert second.history() == []


def test_str_preview():
    text = str(Recipe(["a", "b", "c", "d"]))
    assert "- d" not in text and "ещё 1" in text


def test_process_returns_list():
    result = CookingPipeline([create_heater(180)]).process(["лук"])
    assert result == ["лук_heated_180C"]
