from typing import Protocol
from pokebattle.core.species import Evolution, EvolutionTrigger, Species


class SpeciesNotFound(Exception):
    pass


class Repository(Protocol):

    def get_species(name: str) -> Species:
        pass