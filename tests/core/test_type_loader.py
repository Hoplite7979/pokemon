"""
File Name: test_type_loader.py
File Description: Test Functions to test the load_type_chart function
"""

from pathlib import Path

import pytest

from pokebattle.core.types import PokemonType, load_type_chart

# Stage 1, Task 4


def test_loads_valid_file():
    chart = load_type_chart(Path("data/types.yaml"))
    assert chart.multiplier(PokemonType.FIRE, PokemonType.GRASS) == 2.0
    assert chart.multiplier(PokemonType.FIRE, PokemonType.WATER) == 0.5
    assert chart.multiplier(PokemonType.NORMAL, PokemonType.GHOST) == 0.0
    assert chart.multiplier(PokemonType.NORMAL, PokemonType.FIRE) == 1.0


def test_unknown_attacking_type_raises():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_1.yaml"))


def test_unknown_defending_type_raises():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_2.yaml"))


def test_missing_type_raises():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_3.yaml"))


def test_missing_key_raises():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_4.yaml"))


def test_type_in_two_lists_raises():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_5.yaml"))


def test_missing_super_effective_section():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_6.yaml"))


def test_missing_not_super_effective_section():
    with pytest.raises(ValueError):
        load_type_chart(Path("tests/test_data/invalid_yaml_7.yaml"))


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_type_chart(Path(tmp_path / "nothing_here.yaml"))


# Stage 1 Task 5
@pytest.mark.parametrize(
    "attack, defend, expected",
    [
        (PokemonType.FIRE, (PokemonType.GRASS,), 2.0),
        (PokemonType.WATER, (PokemonType.WATER,), 0.5),
        (PokemonType.NORMAL, (PokemonType.GHOST,), 0.0),
        (PokemonType.GHOST, (PokemonType.NORMAL,), 0.0),
        (PokemonType.GROUND, (PokemonType.FLYING,), 0.0),
        (PokemonType.ELECTRIC, (PokemonType.GROUND,), 0.0),
        (PokemonType.PSYCHIC, (PokemonType.DARK,), 0.0),
        (PokemonType.FIGHTING, (PokemonType.GHOST,), 0.0),
        (PokemonType.DRAGON, (PokemonType.DRAGON,), 2.0),
        (PokemonType.GHOST, (PokemonType.STEEL,), 0.5),
        (PokemonType.DARK, (PokemonType.STEEL,), 0.5),
        (PokemonType.FIRE, (PokemonType.GRASS, PokemonType.STEEL), 4.0),
        (PokemonType.FIRE, (PokemonType.WATER, PokemonType.DRAGON), 0.25),
        (PokemonType.ELECTRIC, (PokemonType.WATER, PokemonType.GROUND), 0.0),
        (PokemonType.ICE, (PokemonType.DRAGON, PokemonType.GROUND), 4.0),
    ],
)
def test_effectiveness_multiplies_both_types(attack, defend, expected):
    chart = load_type_chart(Path("data/types.yaml"))
    assert chart.effectiveness(attack, defend) == expected
