"""
File Name: types.py
File Description: Contains the PokemonType and TypeChart classes.
"""
# from dataclasses import dataclass
from enum import Enum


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


pretend_yaml_type_chart = {(PokemonType.FIRE, PokemonType.GRASS): 2.0,
                           (PokemonType.FIRE, PokemonType.FIRE): 0.5,
                           (PokemonType.FIRE, PokemonType.WATER): 0.5,
                           (PokemonType.GRASS, PokemonType.GRASS): 0.5,
                           (PokemonType.GRASS, PokemonType.FIRE): 0.5,
                           (PokemonType.GRASS, PokemonType.WATER): 2.0,
                           (PokemonType.WATER, PokemonType.GRASS): 0.5,
                           (PokemonType.WATER, PokemonType.FIRE): 2.0,
                           (PokemonType.WATER, PokemonType.WATER): 0.5}

class TypeChart:
    """All types in the game attacking and defending each other. 
    Defines the multipliers for each pair.

    Attributes:
        chart: The type chart dictionary
    """

    def __init__(self, multiplier_input: dict):
        """Initializes the type chart dictionary
        
        Args:
            multiplier_input
        """
        self.type_chart = pretend_yaml_type_chart.copy()

        return self.multiplier(multiplier_input.keys()[0], multiplier_input.keys()[1])
    

    def multiplier(self, attacking_type: PokemonType, defending_type: PokemonType) -> float:
        """Initializes the type chart dictionary
                
        Args:
            attacking_type: Pokemon type attacking
            defending_type: Pokemon type receiving the attack

        return:
            float, either 0.0, 0.25, 0.5, 1.0, 2.0, 4.0
        """
        if (attacking_type, defending_type) in self.type_chart:
            return self.type_chart[(attacking_type, defending_type), 1.0] # Default 1.0