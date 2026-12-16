"""
File Name: test_stats.py
File Description: Test Functions to test all the classes in the stats.py file
"""

import dataclasses

import pytest

from pokebattle.core.stats import BaseStats, EVs, IVs, Stat


# Stage 2, Task 0
def test_stat_has_six_members():
    assert len(Stat) == 6


def test_valid_ivs_are_stored():
    test_pokemon_ivs = IVs(24, 12, 31, 16, 23, 5)
    assert test_pokemon_ivs.attack == 12 and test_pokemon_ivs.speed == 5


def test_iv_too_high_raises():
    with pytest.raises(ValueError, match="32"):  # match checks if error message contains text "32"
        IVs(24, 32, 30, 16, 23, 5)


def test_iv_negative_raises():
    with pytest.raises(ValueError):
        IVs(24, -1, 30, 16, 23, 5)


def test_ev_over_252_raises():
    with pytest.raises(ValueError):
        EVs(253, 12, 30, 16, 23, 5)


def test_ev_total_over_510_raises():
    with pytest.raises(ValueError, match="510"):
        EVs(252, 252, 7, 0, 0, 0)


def test_ev_total_exactly_510_is_fine():
    EVs(252, 252, 6, 0, 0, 0)


def test_base_stat_zero_raises():
    with pytest.raises(ValueError):
        BaseStats(100, 100, 100, 0, 100, 100)


def test_ivs_are_frozen():
    test_pokemon_ivs = IVs(24, 12, 31, 16, 23, 5)

    with pytest.raises(dataclasses.FrozenInstanceError):
        test_pokemon_ivs.attack = 20
