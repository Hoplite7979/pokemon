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


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_type_chart(Path(tmp_path / "nothing_here.yaml"))
