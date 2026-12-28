from typing import Protocol
from pokebattle.core.species import Species


class SpeciesNotFoundError(Exception):
    pass


class Repository(Protocol):

    def get_species(self, name: str) -> Species:
        pass