from dataclasses import dataclass
import random
from .models import Pokemon


TYPE_CHART: dict[str, dict[str, float]] = {
    "fire": {"grass": 2.0, "water": 0.5, "fire": 0.5},
    "water": {"fire": 2.0, "grass": 0.5, "water": 0.5},
    "grass": {"water": 2.0, "fire": 0.5, "grass": 0.5},
    "electric": {"water": 2.0, "grass": 0.5, "electric": 0.5},
}


@dataclass
class BattleResult:
    winner: Pokemon
    loser: Pokemon
    turns: int
    log: list[str]


class BattleEngine:
    def __init__(self, max_turns: int = 50, seed: int | None = None) -> None:
        self.max_turns = max_turns
        self._rng = random.Random(seed)

    @staticmethod
    def type_multiplier(attacker_type: str, defender: Pokemon) -> float:
        atk_key = attacker_type.strip().lower()
        chart = TYPE_CHART.get(atk_key, {})
        multiplier = 1.0

        def_types = [defender.primary_type]
        if defender.secondary_type:
            def_types.append(defender.secondary_type)

        for d_type in def_types:
            multiplier *= chart.get(d_type.strip().lower(), 1.0)
        return multiplier

    def calculate_damage(self, attacker: Pokemon, defender: Pokemon) -> tuple[int, float]:
        multiplier = self.type_multiplier(attacker.primary_type, defender)
        base = (((2 * attacker.level / 5 + 2) * attacker.attack / max(1, defender.defense)) / 5) + 2
        variance = self._rng.uniform(0.85, 1.0)
        damage = max(1, int(base * multiplier * variance))
        return damage, multiplier

    def simulate_battle(self, p1: Pokemon, p2: Pokemon) -> BattleResult:
        p1.reset_hp()
        p2.reset_hp()
        log: list[str] = [f"¡Comienza la batalla entre {p1.name} y {p2.name}!"]

        for turn in range(1, self.max_turns + 1):
            if p1.speed > p2.speed:
                order = [(p1, p2), (p2, p1)]
            elif p2.speed > p1.speed:
                order = [(p2, p1), (p1, p2)]
            else:
                order = [(p1, p2), (p2, p1)] if self._rng.choice([True, False]) else [(p2, p1), (p1, p2)]

            for attacker, defender in order:
                if attacker.is_fainted() or defender.is_fainted():
                    continue

                damage, mult = self.calculate_damage(attacker, defender)
                dealt = defender.take_damage(damage)
                eff_msg = ""
                if mult > 1.0:
                    eff_msg = " ¡Es súper eficaz!"
                elif mult < 1.0:
                    eff_msg = " No es muy eficaz..."

                log.append(
                    f"Turno {turn}: {attacker.name} ataca a {defender.name} por {dealt} de daño"
                    f"{eff_msg} ({defender.name} PS restantes: {defender.current_hp}/{defender.hp})"
                )

                if defender.is_fainted():
                    log.append(f"¡{defender.name} se ha debilitado! Ganador: {attacker.name}.")
                    return BattleResult(winner=attacker, loser=defender, turns=turn, log=log)

        # Desempate por porcentaje de vida restante si se llega al límite de turnos
        p1_ratio = p1.current_hp / p1.hp
        p2_ratio = p2.current_hp / p2.hp
        if p1_ratio >= p2_ratio:
            log.append(f"Límite de turnos alcanzado. Ganador por mayor PS restante: {p1.name}.")
            return BattleResult(winner=p1, loser=p2, turns=self.max_turns, log=log)

        log.append(f"Límite de turnos alcanzado. Ganador por mayor PS restante: {p2.name}.")
        return BattleResult(winner=p2, loser=p1, turns=self.max_turns, log=log)