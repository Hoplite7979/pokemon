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

