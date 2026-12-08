"""
File Name: types.py
File Description: Contains the PokemonType and TypeChart classes.
"""

# from dataclasses import dataclass
from enum import Enum

ALLOWED_MULTIPLIERS = (0.0, 0.5, 2.0)


class PokemonType(Enum):
    """All pokemon types accessible with this class.

    Attributes:
        None
    """

    NORMAL = "normal"
    FIGHTING = "fighting"
    POISON = "poison"
    GROUND = "ground"
    FLYING = "flying"
    BUG = "bug"
    ROCK = "rock"
    GHOST = "ghost"
    STEEL = "steel"
    FIRE = "fire"
    WATER = "water"
    ELECTRIC = "electric"
    GRASS = "grass"
    ICE = "ice"
    PSYCHIC = "psychic"
    DRAGON = "dragon"
    DARK = "dark"


class TypeChart:
    """All types in the game attacking and defending each other.
    Defines the multipliers for each pair.

    Attributes:
        type_matchups: The type chart dictionary
    """

    def __init__(self, type_matchups: dict[tuple[PokemonType, PokemonType], float]) -> None:
        """Initializes the type chart dictionary.
        Checks if multiplier is a valid value of 0.0, 0.5, or 2.0

        Args:
            type_matchups: The type chart dictionary
        """

        self.type_matchups = type_matchups.copy()
        for key, value in type_matchups.items():
            if value not in ALLOWED_MULTIPLIERS:
                raise ValueError(f"Invalid multiplier {value} for {key[0]} -> {key[1]}")

    def multiplier(self, attacking_type: PokemonType, defending_type: PokemonType) -> float:
        """Calculates the multiplier between an attacking type and
        a defending type.

        Args:
            attacking_type: Pokemon type attacking
            defending_type: Pokemon type receiving the attack

        return:
            float, either 0.0, 0.5, 1.0, 2.0
        """
        return self.type_matchups.get((attacking_type, defending_type), 1.0)  # Default 1.0

    def effectiveness(
        self,
        attacking: PokemonType,
        defending: tuple[PokemonType] | tuple[PokemonType, PokemonType],
    ) -> float:
        """Calculates the effectiveness between an attacking type and
        a defending type or two defending types.

        Args:
            attacking: Pokemon type attacking
            defending: Pokemon type(s) receiving the attack, can be either 1 or 2 types

        return:
            float, either 0.0, 0.25, 0.5, 1.0, 2.0, 4.0
        """

        if len(defending) == 0:
            raise ValueError("No defending type was provided")
        elif len(defending) == 1:
            return self.multiplier(attacking, defending[0])
        elif len(defending) == 2:
            if defending[0] == defending[1]:
                raise ValueError("Both defending types are identical, they must be different")

            return self.multiplier(attacking, defending[0]) * self.multiplier(
                attacking, defending[1]
            )
        else:
            raise ValueError("More than two defending types were provided")
