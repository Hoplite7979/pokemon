"""
File Name: test_stats.py
File Description: Test Functions to test all the classes in the stats.py file
"""

import dataclasses

import pytest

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


# Stage 2 Task 1
def test_garchomp_stats():
    assert calc_hp(108, 24, 74, 78) == 289  # hp
    assert calc_stat(130, 12, 190, 78, 1.1) == 278  # attack
    assert calc_stat(95, 30, 91, 78, 1.0) == 193  # defense
    assert calc_stat(80, 16, 48, 78, 0.9) == 135  # sp attack
    assert calc_stat(85, 23, 84, 78, 1.0) == 171  # sp defense
    assert calc_stat(102, 5, 23, 78, 1.0) == 171  # speed


def test_level_1_minimum_stats():
    assert calc_hp(45, 0, 0, 1) == 11
    assert calc_stat(45, 0, 0, 1, 1.0) == 5


def test_level_100_max_stat():
    assert calc_stat(255, 31, 252, 100, 1.1) == 669


def test_level_out_of_range_raises():
    with pytest.raises(ValueError):
        calc_hp(45, 0, 0, 0)

    with pytest.raises(ValueError):
        calc_stat(45, 0, 0, 101, 1.0)


# Stage 2 Task 2
def test_adamant_multipliers():
    poke_nature = Nature("adamant", Stat.ATTACK, Stat.SP_ATTACK)
    assert poke_nature.multiplier(Stat.ATTACK) == 1.1
    assert poke_nature.multiplier(Stat.SPEED) == 1.0
    assert poke_nature.multiplier(Stat.SP_ATTACK) == 0.9


def test_neutral_nature_is_all_ones():
    poke_nature = Nature("hardy", None, None)
    assert poke_nature.multiplier(Stat.ATTACK) == 1.0
    assert poke_nature.multiplier(Stat.DEFENSE) == 1.0
    assert poke_nature.multiplier(Stat.SPEED) == 1.0
    assert poke_nature.multiplier(Stat.SP_ATTACK) == 1.0
    assert poke_nature.multiplier(Stat.SP_DEFENSE) == 1.0


def test_nature_cannot_touch_hp():
    with pytest.raises(ValueError):
        Nature("fake", Stat.HP, Stat.ATTACK)


def test_nature_cannot_affect_the_same_stat():
    with pytest.raises(ValueError):
        Nature("fake", Stat.ATTACK, Stat.ATTACK)


def test_nature_needs_both_or_neither():
    with pytest.raises(ValueError):
        Nature("fake", Stat.ATTACK, None)


def test_load_natures_has_25():
    all_natures = load_natures("data/natures.yaml")

    assert len(all_natures) == 25

    i = 0
    for _key, val in all_natures.items():
        if val.increased is None:
            i += 1

    assert i == 5


def test_unknown_stat_in_yaml_raises():
    with pytest.raises(ValueError, match="speeed"):
        load_natures("tests/test_data/invalid_yaml_8.yaml")


# Stage 2, Task 3
def test_garchomp_full_stats():
    base = BaseStats(108, 130, 95, 80, 85, 102)
    ivs = IVs(24, 12, 30, 16, 23, 5)
    evs = EVs(74, 190, 91, 48, 84, 23)
    level = 78
    natures = load_natures("data/natures.yaml")
    assert calculate_stats(base, ivs, evs, level, natures["adamant"]) == {
        Stat.HP: 289,
        Stat.ATTACK: 278,
        Stat.DEFENSE: 193,
        Stat.SP_ATTACK: 135,
        Stat.SP_DEFENSE: 171,
        Stat.SPEED: 171,
    }
    assert calculate_stats(base, ivs, evs, level, natures["hardy"]) == {
        Stat.HP: 289,
        Stat.ATTACK: 253,
        Stat.DEFENSE: 193,
        Stat.SP_ATTACK: 151,
        Stat.SP_DEFENSE: 171,
        Stat.SPEED: 171,
    }
    assert len(calculate_stats(base, ivs, evs, level, natures["hardy"])) == 6
