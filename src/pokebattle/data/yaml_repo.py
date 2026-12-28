from pathlib import Path
from pokebattle.data.repository import Repository
from pokebattle.core.species import Evolution, Species
from pokebattle.core.stats import Stat, BaseStats
from pokebattle.core.types import PokemonType
import yaml




def species_from_dict(name: str) -> Species:

    with open("data/species.yaml", encoding="utf-8") as file:
        yaml_dict = yaml.safe_load(file)

    dex_num = yaml_dict[name]["dex_number"]
    catch_rate = yaml_dict[name]["catch_rate"]
    types_tuple = ()
    for i in range(len(yaml_dict[name]["types"])):
        types_tuple += (PokemonType(yaml_dict[name]["types"][i]),)
    base_stats = BaseStats(**yaml_dict[name]["base_stats"])
    evolutions = Evolution(**yaml_dict[name]["evolutions"][0])

    return Species(dex_num, name.casefold(), types_tuple, base_stats, catch_rate, evolutions)


# class YamlRepository(path: Path):
    