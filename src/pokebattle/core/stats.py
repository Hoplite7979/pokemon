"""
File Name: stats.py
File Description: Contains the Stat, BaseStats, IVs, and EVs classes.
"""

# from dataclasses import dataclass
from dataclasses import dataclass, fields
from enum import Enum


class Stat(Enum):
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
    sp_atk: int
    sp_def: int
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


@dataclass(frozen=True)
class IVs:
    hp: int
    attack: int
    defense: int
    sp_atk: int
    sp_def: int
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


@dataclass(frozen=True)
class EVs:
    hp: int
    attack: int
    defense: int
    sp_atk: int
    sp_def: int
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
