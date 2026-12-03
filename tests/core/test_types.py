"""
File Name: test_types.py
File Description: Test Functions to test classes PokemonType and TypeChart
"""
import pytest

from pokebattle.core.types import PokemonType, TypeChart


def test_pokemon_type_enum():
    for t in PokemonType:
        assert isinstance(t.value, str)

    assert len(PokemonType) == 17
    assert PokemonType("water")
    with pytest.raises(ValueError):
        assert PokemonType("fairy")


def test_fire_is_super_effective_against_grass():
    return

pretend_yaml_type_chart = {(PokemonType.FIRE, PokemonType.GRASS): 2.0,
                           (PokemonType.FIRE, PokemonType.FIRE): 0.5,
                           (PokemonType.FIRE, PokemonType.WATER): 0.5,
                           (PokemonType.GRASS, PokemonType.GRASS): 0.5,
                           (PokemonType.GRASS, PokemonType.FIRE): 0.5,
                           (PokemonType.GRASS, PokemonType.WATER): 2.0,
                           (PokemonType.WATER, PokemonType.GRASS): 0.5,
                           (PokemonType.WATER, PokemonType.FIRE): 2.0,
                           (PokemonType.WATER, PokemonType.WATER): 0.5}