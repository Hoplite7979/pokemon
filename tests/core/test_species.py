import dataclasses

import pytest

from pokebattle.core.species import Evolution, EvolutionTrigger, Species
from pokebattle.core.stats import BaseStats
from pokebattle.core.types import PokemonType

garchomp_base = BaseStats(108, 130, 95, 80, 85, 102)
turtwig_base = BaseStats(55, 68, 64, 45, 55, 31)


def test_valid_species_is_stored():
    Species(387, "turtwig", (PokemonType.GRASS), turtwig_base, 44)


def test_valid_species_is_stored():
    garchomp_species = Species(
        445, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND), garchomp_base, 45
    )
    assert garchomp_species.types[1] == PokemonType.GROUND
    assert garchomp_species.base_stats.attack == 130
    assert garchomp_species.evolutions == ()


def test_species_three_types_raises():
    with pytest.raises(ValueError, match="garchomp"):
        Species(
            445,
            "garchomp",
            (PokemonType.DRAGON, PokemonType.GROUND, PokemonType.FIRE),
            garchomp_base,
            45,
        )


def test_species_repeated_types_raises():
    with pytest.raises(ValueError, match="garchomp"):
        Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45)


@pytest.mark.parametrize(
    "invalid_dex, expected_error, parameter",
    [
        (0, ValueError, "garchomp"),
        (494, ValueError, "garchomp"),
    ],
)
def test_species_invalid_dex_num(invalid_dex, expected_error, parameter):
    with pytest.raises(expected_error, match=parameter):
        Species(
            invalid_dex, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND), garchomp_base, 45
        )


@pytest.mark.parametrize(
    "invalid_catch, expected_error, parameter",
    [
        (0, ValueError, "garchomp"),
        (256, ValueError, "garchomp"),
    ],
)
def test_species_invalid_catch_num(invalid_catch, expected_error, parameter):
    with pytest.raises(expected_error, match=parameter):
        Species(
            445, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND), garchomp_base, invalid_catch
        )


def test_level_up_evolution_needs_valid_level():
    with pytest.raises(ValueError, match="gabite"):
        Evolution("gabite", EvolutionTrigger.LEVEL_UP, 150)


def test_level_up_evolution_with_valid_level():
    Evolution("gabite", EvolutionTrigger.LEVEL_UP, 48)


def test_level_up_evolution_needs_level():
    with pytest.raises(ValueError, match="gabite"):
        Evolution("gabite", EvolutionTrigger.LEVEL_UP)


def test_item_evolution_has_item():
    vap_evo = Evolution("vaporeon", EvolutionTrigger.ITEM, None, "water_stone")
    assert vap_evo.item == "water_stone"


def test_item_evolution_needs_item():
    with pytest.raises(ValueError, match="vaporeon"):
        Evolution("vaporeon", EvolutionTrigger.ITEM)


def test_evolution_is_neither_level_up_or_item():
    with pytest.raises(ValueError):
        EvolutionTrigger("trade")


def test_species_is_frozen():
    species = Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND), garchomp_base, 45)
    with pytest.raises(dataclasses.FrozenInstanceError):
        species.catch_rate = 255
