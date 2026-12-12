# Pokemon Battle System

Sistema de gestión y simulación de batallas de Pokémon desarrollado en Python con Programación Orientada a Objetos (POO), `pandas` y empaquetado instalable mediante `pip`.

## Características
- **Tarjeta de Pokémon:** Muestra tipo principal, tipo secundario opcional, nivel y estadísticas (`hp`, `attack`, `defense`, `speed`).
- **Carga de datos:** Lee registros desde `data/pokemon.csv` mediante `pandas`.
- **Operaciones CRUD:** Permite listar, consultar, agregar, modificar y eliminar Pokémon en memoria.
- **Motor de batallas:** Simula combates por turnos considerando velocidad, ventaja de tipo y puntos de salud (`PS`).
- **Interfaz de consola:** Menú interactivo para probar todas las funciones desde la terminal.

## Estructura del proyecto

```text
pokemon-battle-system/
├── pyproject.toml
├── README.md
├── data/
│   └── pokemon.csv
├── src/
│   └── pokemon_battle/
│       ├── __init__.py
│       ├── models.py
│       ├── manager.py
│       ├── battle.py
│       └── cli.py
└── tests/
    └── test_battle_system.py