from pathlib import Path
from pokemon_battle.battle import BattleEngine
from pokemon_battle.manager import PokemonManager
from pokemon_battle.models import Pokemon


def _localizar_csv() -> Path | None:
    candidatos = [
        Path("data/pokemon.csv"),
        Path("instalacion/data/pokemon.csv"),
        Path("pokemon-battle-system/data/pokemon.csv"),
        Path("pokemon.csv"),
    ]
    for ruta in candidatos:
        if ruta.exists():
            return ruta
    return None


def _leer_entero(mensaje: str, por_defecto: int | None = None) -> int:
    while True:
        raw = input(mensaje).strip()
        if not raw and por_defecto is not None:
            return por_defecto
        try:
            return int(raw)
        except ValueError:
            print("Ingresa un número entero válido.")


def _mostrar_menu() -> None:
    print("\n=== SISTEMA DE BATALLAS POKÉMON ===")
    print("1. Ver tarjeta de un Pokémon")
    print("2. Listar Pokémon (primeros 20)")
    print("3. Agregar nuevo Pokémon")
    print("4. Modificar Pokémon existente")
    print("5. Eliminar Pokémon")
    print("6. Simular batalla entre dos Pokémon")
    print("7. Recargar desde CSV")
    print("0. Salir")


def _agregar_pokemon(manager: PokemonManager) -> None:
    name = input("Nombre: ").strip()
    primary_type = input("Tipo principal (ej. Fire, Water, Grass): ").strip()
    secondary_raw = input("Tipo secundario (opcional, Enter para omitir): ").strip()
    secondary_type = secondary_raw if secondary_raw else None
    hp = _leer_entero("HP: ")
    attack = _leer_entero("Attack: ")
    defense = _leer_entero("Defense: ")
    speed = _leer_entero("Speed: ")
    level = _leer_entero("Nivel [50]: ", por_defecto=50)

    pokemon = Pokemon(
        name=name,
        primary_type=primary_type,
        secondary_type=secondary_type,
        hp=hp,
        attack=attack,
        defense=defense,
        speed=speed,
        level=level,
    )
    manager.add_pokemon(pokemon)
    print(f"Pokémon '{pokemon.name}' agregado correctamente.")


def _modificar_pokemon(manager: PokemonManager) -> None:
    name = input("Nombre del Pokémon a modificar: ").strip()
    actual = manager.get_pokemon(name)
    print(actual.card())
    print("Deja en blanco para conservar el valor actual.")

    cambios: dict[str, object] = {}
    nuevo_tipo = input(f"Tipo principal [{actual.primary_type}]: ").strip()
    if nuevo_tipo:
        cambios["primary_type"] = nuevo_tipo

    for campo, valor_actual in [
        ("hp", actual.hp),
        ("attack", actual.attack),
        ("defense", actual.defense),
        ("speed", actual.speed),
        ("level", actual.level),
    ]:
        raw = input(f"{campo} [{valor_actual}]: ").strip()
        if raw:
            cambios[campo] = int(raw)

    if cambios:
        actualizado = manager.update_pokemon(name, **cambios)
        print("Pokémon actualizado:")
        print(actualizado.card())
    else:
        print("No se realizaron cambios.")


def _simular_batalla(manager: PokemonManager, engine: BattleEngine) -> None:
    p1_nombre = input("Primer Pokémon: ").strip()
    p2_nombre = input("Segundo Pokémon: ").strip()

    p1 = manager.get_pokemon(p1_nombre)
    p2 = manager.get_pokemon(p2_nombre)

    resultado = engine.simulate_battle(p1, p2)
    print("\n--- REGISTRO DE BATALLA ---")
    for linea in resultado.log:
        print(linea)
    print(f"\nGanador final: {resultado.winner.name} en {resultado.turns} turno(s).")


def main() -> None:
    manager = PokemonManager()
    engine = BattleEngine(max_turns=50)

    csv_path = _localizar_csv()
    if csv_path:
        total = manager.load_from_csv(csv_path)
        print(f"Cargados {total} Pokémon desde '{csv_path}'.")
    else:
        print("Aviso: no se encontró pokemon.csv automáticamente. Puedes agregar Pokémon o recargar.")

    while True:
        _mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre del Pokémon: ").strip()
                print(manager.get_pokemon(nombre).card())
            elif opcion == "2":
                lista = manager.list_pokemons()[:20]
                for p in lista:
                    print(f"- {p.name} ({p.format_type()}) | HP:{p.hp} ATK:{p.attack} DEF:{p.defense} SPE:{p.speed}")
                print(f"Mostrando {len(lista)} de {len(manager.list_pokemons())} registrados.")
            elif opcion == "3":
                _agregar_pokemon(manager)
            elif opcion == "4":
                _modificar_pokemon(manager)
            elif opcion == "5":
                nombre = input("Nombre del Pokémon a eliminar: ").strip()
                manager.delete_pokemon(nombre)
                print(f"Pokémon '{nombre}' eliminado.")
            elif opcion == "6":
                _simular_batalla(manager, engine)
            elif opcion == "7":
                ruta_raw = input(f"Ruta del CSV [{csv_path or 'data/pokemon.csv'}]: ").strip()
                ruta = Path(ruta_raw) if ruta_raw else (csv_path or Path("data/pokemon.csv"))
                total = manager.load_from_csv(ruta)
                print(f"Recargados {total} Pokémon desde '{ruta}'.")
            elif opcion == "0":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida.")
        except (KeyError, ValueError, AttributeError, FileNotFoundError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()