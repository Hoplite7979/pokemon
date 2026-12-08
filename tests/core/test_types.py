"""
File Name: test_types.py
File Description: Test Functions to test classes PokemonType and TypeChart
"""

import pytest

from pokebattle.core.types import PokemonType, TypeChart


# Stage 1, Task 0
def test_pokemon_type_enum():
    for t in PokemonType:
        assert isinstance(t.value, str)


def test_amount_of_types():
    assert len(PokemonType) == 17


def test_valid_type_lookup():
    assert PokemonType("water") == PokemonType.WATER


def test_invalid_type_lookup():
    with pytest.raises(ValueError):
        assert PokemonType("fairy")


# Stage 1, Task 1
pretend_yaml_type_chart = {
    (PokemonType.FIRE, PokemonType.GRASS): 2.0,
    (PokemonType.FIRE, PokemonType.FIRE): 0.5,
    (PokemonType.FIRE, PokemonType.WATER): 0.5,
    (PokemonType.GRASS, PokemonType.GRASS): 0.5,
    (PokemonType.GRASS, PokemonType.FIRE): 0.5,
    (PokemonType.GRASS, PokemonType.WATER): 2.0,
    (PokemonType.WATER, PokemonType.GRASS): 0.5,
    (PokemonType.WATER, PokemonType.FIRE): 2.0,
    (PokemonType.WATER, PokemonType.WATER): 0.5,
}


def test_listed_chart_returns_its_multiplier():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.multiplier(PokemonType.FIRE, PokemonType.GRASS)
    assert result == 2.0


def test_unlisted_chart_returns_its_multiplier():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.multiplier(PokemonType.FIRE, PokemonType.NORMAL)
    assert result == 1.0


def test_invalid_multiplier_raises():
    with pytest.raises(ValueError):
        TypeChart({(PokemonType.FIRE, PokemonType.GRASS): 3.0})


def test_editing_original_dict_does_not_change_chart():
    original = {(PokemonType.FIRE, PokemonType.GRASS): 2.0}
    chart = TypeChart(original)
    original[(PokemonType.FIRE, PokemonType.GRASS)] = 0.5
    assert chart.multiplier(PokemonType.FIRE, PokemonType.GRASS) == 2.0


def test_immunity_is_allowed():
    immunity = {(PokemonType.NORMAL, PokemonType.GHOST): 0.0}
    chart = TypeChart(immunity)
    assert chart.multiplier(PokemonType.NORMAL, PokemonType.GHOST) == 0.0


# Stage 1, Task 2
pretend_yaml_type_chart = {
    (PokemonType.FIRE, PokemonType.GRASS): 2.0,
    (PokemonType.FIRE, PokemonType.STEEL): 2.0,
    (PokemonType.FIRE, PokemonType.WATER): 0.5,
    (PokemonType.FIRE, PokemonType.DRAGON): 0.5,
    (PokemonType.ELECTRIC, PokemonType.WATER): 2.0,
    (PokemonType.ELECTRIC, PokemonType.GROUND): 0.0,
    (PokemonType.ICE, PokemonType.DRAGON): 2.0,
    (PokemonType.ICE, PokemonType.GROUND): 2.0,
}


def test_single_type_defender_matches_multiplier():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(PokemonType.FIRE, (PokemonType.GRASS))
    assert result == 2.0


def test_dual_type_four_times():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(PokemonType.FIRE, (PokemonType.GRASS, PokemonType.STEEL))
    assert result == 4.0


def test_dual_type_quarter():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(PokemonType.FIRE, (PokemonType.WATER, PokemonType.DRAGON))
    assert result == 0.25


def test_one_immunity_beats_a_weakness():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(
        PokemonType.ELECTRIC, (PokemonType.WATER, PokemonType.GROUND)
    )
    assert result == 0.0


def test_weakness_and_resistance_cancel():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(PokemonType.FIRE, (PokemonType.GRASS, PokemonType.WATER))
    assert result == 1.0


def test_garchomp_ice_weakness():
    input_chart = TypeChart(pretend_yaml_type_chart)
    result = input_chart.effectiveness(PokemonType.ICE, (PokemonType.DRAGON, PokemonType.GROUND))
    assert result == 4.0


def test_empty_defending_types_raises():
    input_chart = TypeChart(pretend_yaml_type_chart)
    with pytest.raises(ValueError):
        input_chart.effectiveness(PokemonType.FIRE, ())


def test_three_defending_types_raises():
    input_chart = TypeChart(pretend_yaml_type_chart)
    with pytest.raises(ValueError):
        input_chart.effectiveness(
            PokemonType.FIRE, (PokemonType.GRASS, PokemonType.WATER, PokemonType.STEEL)
        )


def test_duplicate_defending_type_raises():
    input_chart = TypeChart(pretend_yaml_type_chart)
    with pytest.raises(ValueError):
        input_chart.effectiveness(PokemonType.FIRE, (PokemonType.GRASS, PokemonType.GRASS))
