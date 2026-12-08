"""
File Name: test_types.py
File Description: Test Functions to test classes PokemonType and TypeChart
"""

import pytest

from pokebattle.core.types import PokemonType, TypeChart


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
