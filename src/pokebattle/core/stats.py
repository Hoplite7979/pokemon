"""
File Name: stats.py
File Description: Contains the Stat, BaseStats, IVs, and EVs classes.
"""

# from dataclasses import dataclass
from dataclasses import dataclass, fields
from enum import Enum
from pathlib import Path

import yaml


class Stat(Enum):
    """All pokemon stats accessible with this class.

    Attributes:
        All the 6 types as enums
    """

    HP = "hp"
    ATTACK = "attack"
    DEFENSE = "defense"
    SP_ATTACK = "sp_attack"
    SP_DEFENSE = "sp_defense"
    SPEED = "speed"


@dataclass(frozen=True)
class BaseStats:
    hp: int
    attack: int
    defense: int
    sp_attack: int
    sp_defense: int
    speed: int

    def __post_init__(self) -> None:
        for f in fields(self):
            # Check if a stat's iv is between 0 and 31
            value = getattr(self, f.name)
            if value < 1 or value > 255:
                raise ValueError(
                    f"Base Stats need to be between 1 and 255 - {f.name} has a base state of \
                        {value}, which is out of that range."
                )

    def get(self, stat: Stat) -> int:
        value = getattr(self, stat.value)
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")
        return value


@dataclass(frozen=True)
class IVs:
    hp: int
    attack: int
    defense: int
    sp_attack: int
    sp_defense: int
    speed: int

    def __post_init__(self) -> None:
        for f in fields(self):
            # Check if a stat's iv is between 0 and 31
            value = getattr(self, f.name)
            if value < 0 or value > 31:
                raise ValueError(
                    f"IVs need to be between 0 and 31 - {f.name} has an IV of {value}, which is \
                        out of that range."
                )

    def get(self, stat: Stat) -> int:
        value = getattr(self, stat.value)
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")
        return value


@dataclass(frozen=True)
class EVs:
    hp: int
    attack: int
    defense: int
    sp_attack: int
    sp_defense: int
    speed: int

    def __post_init__(self) -> None:

        # Grab all 6 integer values dynamically
        total_values = 0
        for f in fields(self):
            value = getattr(self, f.name)

            # Check if a stat's ev is between 0 and 252
            if value < 0 or value > 252:
                raise ValueError(
                    f"EVs need to be between 0 and 252 - {f.name} has an EV of {value}, which is \
                        out of that range."
                )

            total_values += value

        # Check combined total is less than 510
        if total_values > 510:
            raise ValueError(f"Total sum of EVs cannot exceed 510 - got {total_values}")

    def get(self, stat: Stat) -> int:
        value = getattr(self, stat.value)
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")
        return value


def calc_hp(base: int, iv: int, ev: int, level: int) -> int:
    # Check if it's a valid level
    if level < 1 or level > 100:
        raise ValueError(f"Level {level} is out of limits, should be between 1 and 100")

    return int(((((2 * base) + iv + (ev // 4)) * level) // 100) + level + 10)


def calc_stat(base: int, iv: int, ev: int, level: int, nature_multiplier: float) -> int:
    # Check if it's a valid level
    if level < 1 or level > 100:
        raise ValueError(f"Level {level} is out of limits, should be between 1 and 100")

    return int((((((2 * base) + iv + (ev // 4)) * level) // 100) + 5) * nature_multiplier)


@dataclass(frozen=True)
class Nature:
    name: str
    increased: Stat | None
    decreased: Stat | None

    def __post_init__(self) -> None:

        # Checking if stat is HP
        if self.increased == Stat.HP or self.decreased == Stat.HP:
            raise ValueError("Natures cannot alter the HP stat")

        # Checking valid increased and decrease values
        if (self.increased is None) != (self.decreased is None):
            raise ValueError("increased and decreased stats must be both set or both be None")
        if self.increased is not None and self.increased is self.decreased:
            raise ValueError("Neutral natures should set increased and decreased to None")

    def multiplier(self, stat: Stat) -> float:
        if stat is self.increased:
            return 1.1
        elif stat is self.decreased:
            return 0.9

        return 1.0


def load_natures(path: Path) -> dict[str, Nature]:

    with open(path, encoding="utf-8") as file:
        yaml_dict = yaml.safe_load(file)

    output_nature_dict = {}

    for nature_name, val in yaml_dict.items():
        increased = val["increased"]
        decreased = val["decreased"]

        if increased is None and decreased is None:
            output_nature_dict[nature_name] = Nature(nature_name, None, None)
            continue

        output_nature_dict[nature_name] = Nature(nature_name, Stat(increased), Stat(decreased))

    return output_nature_dict


def calculate_stats(
    base: BaseStats, ivs: IVs, evs: EVs, level: int, nature: Nature
) -> dict[Stat, int]:

    final_stats_dict = {}

    for stat in Stat:
        if stat is Stat.HP:
            calculated = calc_hp(base.hp, ivs.hp, evs.hp, level)
        else:
            calculated = calc_stat(
                base.get(stat), ivs.get(stat), evs.get(stat), level, nature.multiplier(stat)
            )

        final_stats_dict[stat] = calculated

    return final_stats_dict
