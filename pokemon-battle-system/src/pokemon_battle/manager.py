from pathlib import Path
import pandas as pd
from .models import Pokemon


class PokemonManager:
    def __init__(self) -> None:
        self._pokemons: dict[str, Pokemon] = {}

    @staticmethod
    def _normalizar_llave(nombre: str) -> str:
        return nombre.strip().lower()

    def load_from_csv(self, csv_path: str | Path) -> int:
        """Carga registros desde pokemon.csv usando pandas y construye objetos Pokemon."""
        df = pd.read_csv(csv_path)
        cargados = 0

        for _, row in df.iterrows():
            name = str(row.get("Name", row.get("name", row.get("nombre", "")))).strip()
            if not name or name.lower() == "nan":
                continue

            primary_type = str(
                row.get("Type 1", row.get("type_1", row.get("tipo", "Normal")))
            ).strip()
            raw_secondary = row.get("Type 2", row.get("type_2", None))
            secondary_type = (
                str(raw_secondary).strip()
                if raw_secondary is not None and pd.notna(raw_secondary) and str(raw_secondary).strip() != ""
                else None
            )

            hp = int(row.get("HP", row.get("hp", 50)))
            attack = int(row.get("Attack", row.get("attack", row.get("ataque", 50))))
            defense = int(row.get("Defense", row.get("defense", row.get("defensa", 50))))
            speed = int(row.get("Speed", row.get("speed", row.get("velocidad", 50))))

            pokemon = Pokemon(
                name=name,
                primary_type=primary_type,
                secondary_type=secondary_type,
                hp=hp,
                attack=attack,
                defense=defense,
                speed=speed,
            )
            self._pokemons[self._normalizar_llave(name)] = pokemon
            cargados += 1

        return cargados

    def add_pokemon(self, pokemon: Pokemon) -> None:
        """Agrega un nuevo Pokémon al sistema."""
        key = self._normalizar_llave(pokemon.name)
        if key in self._pokemons:
            raise ValueError(f"Ya existe un Pokémon llamado '{pokemon.name}'.")
        self._pokemons[key] = pokemon

    def get_pokemon(self, name: str) -> Pokemon:
        """Obtiene un Pokémon por su nombre."""
        key = self._normalizar_llave(name)
        if key not in self._pokemons:
            raise KeyError(f"No se encontró el Pokémon '{name}'.")
        return self._pokemons[key]

    def update_pokemon(self, name: str, **cambios) -> Pokemon:
        """Modifica características de un Pokémon existente (ej. hp=120, attack=95)."""
        pokemon = self.get_pokemon(name)
        for attr, valor in cambios.items():
            if not hasattr(pokemon, attr):
                raise AttributeError(f"El atributo '{attr}' no existe en Pokemon.")
            setattr(pokemon, attr, valor)
        pokemon.validar_estadisticas()
        pokemon.reset_hp()
        return pokemon

    def delete_pokemon(self, name: str) -> None:
        """Elimina un Pokémon del sistema."""
        key = self._normalizar_llave(name)
        if key not in self._pokemons:
            raise KeyError(f"No se encontró el Pokémon '{name}' para eliminar.")
        del self._pokemons[key]

    def list_pokemons(self) -> list[Pokemon]:
        """Devuelve la lista de todos los Pokémon registrados."""
        return list(self._pokemons.values())