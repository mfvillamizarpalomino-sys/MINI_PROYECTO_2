from dataclasses import dataclass, field


@dataclass
class Pokemon:
    name: str
    primary_type: str
    hp: int
    attack: int
    defense: int
    speed: int
    secondary_type: str | None = None
    level: int = 50
    current_hp: int = field(init=False)

    def __post_init__(self) -> None:
        self.validar_estadisticas()
        self.current_hp = self.hp

    def validar_estadisticas(self) -> None:
        if not self.name.strip():
            raise ValueError("El nombre del Pokémon no puede estar vacío.")
        for campo, valor in [
            ("hp", self.hp),
            ("attack", self.attack),
            ("defense", self.defense),
            ("speed", self.speed),
            ("level", self.level),
        ]:
            if valor <= 0:
                raise ValueError(f"El atributo '{campo}' debe ser mayor que 0.")

    def reset_hp(self) -> None:
        self.current_hp = self.hp

    def is_fainted(self) -> bool:
        return self.current_hp <= 0

    def take_damage(self, damage: int) -> int:
        actual_damage = max(0, min(damage, self.current_hp))
        self.current_hp -= actual_damage
        return actual_damage

    def format_type(self) -> str:
        if self.secondary_type and self.secondary_type.lower() not in ("", "none", "nan"):
            return f"{self.primary_type}/{self.secondary_type}"
        return self.primary_type

    def card(self) -> str:
        """Devuelve la tarjeta con las características y estadísticas del Pokémon."""
        return (
            f"=== TARJETA POKÉMON ===\n"
            f"Nombre : {self.name} (Nv. {self.level})\n"
            f"Tipo   : {self.format_type()}\n"
            f"PS/HP  : {self.current_hp}/{self.hp}\n"
            f"Ataque : {self.attack}\n"
            f"Defensa: {self.defense}\n"
            f"Veloc. : {self.speed}\n"
            f"======================"
        )