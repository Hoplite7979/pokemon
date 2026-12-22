"""
File Name: types.py
File Description: Contains the PokemonType and TypeChart classes.
"""

# from dataclasses import dataclass
from enum import Enum
from pathlib import Path

import yaml

ALLOWED_MULTIPLIERS = (0.0, 0.5, 2.0)


class PokemonType(Enum):
    """All pokemon types accessible with this class.

    Attributes:
        All the types as enums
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

    def effectiveness(self, attacking: PokemonType, defending: tuple[PokemonType, ...]) -> float:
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


def load_type_chart(path: Path) -> TypeChart:
    """Loads all type matchups into a valid gen 4 type chart object.

    Args:
        path: Path and file to a yaml file with all the type matchups

    return:
        TypeChart
    """

    with open(path, encoding="utf-8") as file:
        yaml_dict = yaml.safe_load(file)

    for t in PokemonType:
        if t.value not in yaml_dict:
            raise ValueError(f"'{t.value}' isn't present in the yaml input file.")

    type_chart_input = {}

    for key, val in yaml_dict.items():
        error_handle_invalid_types(key)

        if "super_effective" not in val:
            raise ValueError(
                f"Under '{key}', a super_effective section isn't present in the input yaml file."
            )
        elif "not_very_effective" not in val:
            raise ValueError(
                f"Under '{key}', a not_very_effective section isn't present in the input yaml file."
            )
        elif "no_effect" not in val:
            raise ValueError(
                f"Under '{key}', a no_effect section isn't present in the input yaml file."
            )

        att_type = key
        super_eff = val.get("super_effective")
        not_eff = val.get("not_very_effective")
        no_eff = val.get("no_effect")

        all_effects = super_eff + not_eff + no_eff

        if len(all_effects) == len(set(all_effects)):
            for defending in super_eff:
                error_handle_invalid_types(defending)
                type_chart_input[(PokemonType(att_type), PokemonType(defending))] = 2.0

            for defending in not_eff:
                error_handle_invalid_types(defending)
                type_chart_input[(PokemonType(att_type), PokemonType(defending))] = 0.5

            for defending in no_eff:
                error_handle_invalid_types(defending)
                type_chart_input[(PokemonType(att_type), PokemonType(defending))] = 0.0
        else:
            raise ValueError("Duplicate types as defending types. Please adjust yaml file.")

    return TypeChart(type_chart_input)


def error_handle_invalid_types(type_input: str) -> None:
    if type_input not in PokemonType:
        raise ValueError(f"Type {type_input} does not exist in the input yaml file.")

    return None
