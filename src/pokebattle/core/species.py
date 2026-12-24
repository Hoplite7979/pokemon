"""
File Name: species.py
File Description: Contains the Species class.
"""

# from dataclasses import dataclass
from dataclasses import dataclass
from enum import Enum

from pokebattle.core.stats import BaseStats
from pokebattle.core.types import PokemonType


class EvolutionTrigger(Enum):
    LEVEL_UP = "level_up"
    ITEM = "item"


@dataclass(frozen=True)
class Evolution:
    into: str  # The name of the species this evolution evolves into
    trigger: EvolutionTrigger

    # defaults
    min_level: int | None = None
    item: str | None = None

    def __post_init__(self) -> None:

        # Check if a level up evolution has a valid min_level
        if self.trigger is EvolutionTrigger.LEVEL_UP:
            if self.min_level is None:
                raise ValueError(
                    f"For the level up evolution into {self.into}, no minimum level was provided."
                )
            elif self.min_level < 1 or self.min_level > 100:
                raise ValueError(
                    f"For the level up evolution into {self.into}, the minimum level is \
                        out of range (range between levels 1 to 100)."
                )
            return

        # Check if an item evolution has an item
        if self.trigger is EvolutionTrigger.ITEM and self.item is None:
            raise ValueError(f"For the item evolution into {self.into}, there is no item present.")


@dataclass(frozen=True)
class Species:
    dex_number: int
    name: str
    types: tuple[PokemonType, PokemonType]
    base_stats: BaseStats
    catch_rate: int
    evolutions: tuple[Evolution, ...] = ()

    def __post_init__(self) -> None:

        # Check valid dex number
        if self.dex_number < 1 or self.dex_number > 493:
            raise ValueError(
                f"{self.name} has a dex number of {self.dex_number}, which is out of the \
                    1 to 493 range."
            )

        # Check if types are duplicate and valid amount of types
        if len(self.types) == 2 and self.types[0] == self.types[1]:
            raise ValueError(
                f"{self.name} has both identical types, which is an invalid type combo."
            )
        if len(self.types) < 1 or len(self.types) > 2:
            raise ValueError(
                f"{self.name} has an invalid amount of types. Amount of types provided: \
                    {len(self.types)}"
            )

        # Check valid catch rate number
        if self.catch_rate < 1 or self.catch_rate > 255:
            raise ValueError(
                f"{self.name} has a catch rate of {self.catch_rate}, which is outside of the \
                    1 to 255 range."
            )
