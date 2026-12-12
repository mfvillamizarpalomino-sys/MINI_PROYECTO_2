
from pathlib import Path
import unittest
from pokemon_battle import BattleEngine, Pokemon, PokemonManager


class TestPokemonBattleSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.manager = PokemonManager()
        csv_file = Path("data/pokemon.csv")
        if csv_file.exists():
            self.manager.load_from_csv(csv_file)
        else:
            self.manager.add_pokemon(
                Pokemon("Charmander", "Fire", hp=39, attack=52, defense=43, speed=65)
            )
            self.manager.add_pokemon(
                Pokemon("Squirtle", "Water", hp=44, attack=48, defense=65, speed=43)
            )

    def test_crud_operations(self) -> None:
        nuevo = Pokemon("TestMon", "Electric", hp=60, attack=75, defense=50, speed=90)
        self.manager.add_pokemon(nuevo)
        self.assertEqual(self.manager.get_pokemon("TestMon").attack, 75)

        self.manager.update_pokemon("TestMon", attack=95)
        self.assertEqual(self.manager.get_pokemon("TestMon").attack, 95)

        self.manager.delete_pokemon("TestMon")
        with self.assertRaises(KeyError):
            self.manager.get_pokemon("TestMon")

    def test_battle_simulation(self) -> None:
        p1 = self.manager.list_pokemons()[0]
        p2 = self.manager.list_pokemons()[1]
        engine = BattleEngine(max_turns=50, seed=42)
        result = engine.simulate_battle(p1, p2)
        self.assertIn(result.winner, (p1, p2))
        self.assertGreaterEqual(result.turns, 1)


if __name__ == "__main__":
    unittest.main()