import dataclasses

import pytest

from pokebattle.core.types import PokemonType, TypeChart

from pokebattle.core.stats import (
    BaseStats,
    EVs,
    IVs,
    Nature,
    Stat,
    calc_hp,
    calc_stat,
    calculate_stats,
    load_natures,
)

from pokebattle.core.species import EvolutionTrigger, Evolution, Species


garchomp_base = BaseStats(108, 130, 95, 80, 85, 102)

def test_valid_species_is_stored():
    garchomp_species = Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND), garchomp_base, 45)
    assert garchomp_species.types[1] == PokemonType.GROUND
    assert garchomp_species.base_stats.attack == 130
    assert garchomp_species.evolutions == ()


def test_species_three_types_raises():
    with pytest.raises(ValueError, match="garchomp"):
        Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.GROUND, PokemonType.FIRE), garchomp_base, 45)


def test_species_repeated_types_raises():
    with pytest.raises(ValueError, match="garchomp"):
        Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45)


def test_species_repeated_types_raises():
    with pytest.raises(ValueError, match="garchomp"):
        Species(0, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45)


@pytest.mark.parametrize(
    "species, expected_error, parameter",
    [
        Species(0, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45), ValueError, "garchomp",
        Species(494, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45), ValueError, "garchomp",
    ],
)
def test_species_invalid_dex_num(species, expected_error, pattern):
    with pytest.raises(expected_error, match=pattern):
        species


@pytest.mark.parametrize(
    "species, expected_error, parameter",
    [
        Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 0), ValueError, "garchomp",
        Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 256), ValueError, "garchomp",
    ],
)
def test_species_invalid_catch_num(species, expected_error, pattern):
    with pytest.raises(expected_error, match=pattern):
        species


def test_level_up_evolution_needs_level():
    with pytest.raises(ValueError, match="gabite"):
        Evolution("gabite", EvolutionTrigger.LEVEL_UP)


def test_level_up_evolution_needs_item():
    with pytest.raises(ValueError):
        Evolution("vaporeon", EvolutionTrigger.ITEM)


def test_species_is_frozen():
    species = Species(445, "garchomp", (PokemonType.DRAGON, PokemonType.DRAGON), garchomp_base, 45), ValueError, "garchomp"
    with pytest.raises(dataclasses.FrozenInstanceError):
        species.catch_rate = 255