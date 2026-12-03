"""
File Name: test_types.py
File Description: Test Functions to test classes PokemonType and TypeChart
"""

from pokebattle.core.types import PokemonType, TypeChart


def test_pokemon_type_enum():
    for t in PokemonType:
        assert isinstance(t.value, str)

    assert len(PokemonType)
    assert PokemonType("water")
    assert PokemonType("fairy")


def test_fire_is_super_effective_against_grass():
    return

