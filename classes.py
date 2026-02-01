from dataclasses import dataclass

@dataclass(frozen=True)
class Stats:
    max_hp: int
    max_mana: int
    armor: int
    damage: int

class PlayerClass:
    """Base class for all player classes."""
    CLASS_NAME = "Unknown"

    def __init__(self, level: int = 1):
        self.level = level
        self.hp = 0
        self.mana = 0
        self.stats = self._make_stats(level)
        self.hp = self.stats.max_hp
        self.mana = self.stats.max_mana

    def _make_stats(self, level: int) -> Stats:
        """Each subclass must return its Stats for this level."""
        raise NotImplementedError

    def basic_attack_damage(self) -> int:
        return self.stats.damage

    def level_up(self) -> None:
        self.level += 1
        self.stats = self._make_stats(self.level)
        self.hp = self.stats.max_hp
        self.mana = self.stats.max_mana

class Warlock(PlayerClass):
    CLASS_NAME = "Warlock"

    def _make_stats(self, level: int) -> Stats:
        base = Stats(max_hp=140, max_mana=240, armor=5, damage=16)
        growth = Stats(max_hp=10, max_mana=20, armor=0, damage=2)  # keep armor int for now

        return Stats(
            max_hp=base.max_hp + (level - 1) * growth.max_hp,
            max_mana=base.max_mana + (level - 1) * growth.max_mana,
            armor=base.armor + (level - 1) * growth.armor,
            damage=base.damage + (level - 1) * growth.damage,
        )

class Warrior(PlayerClass):
    CLASS_NAME = "Warrior"

    def _make_stats(self, level: int) -> Stats:
        base = Stats(max_hp=180, max_mana=180, armor=10, damage=20)
        growth = Stats(max_hp=16, max_mana=15, armor=0, damage=2)  # keep armor int for now

        return Stats(
            max_hp=base.max_hp + (level - 1) * growth.max_hp,
            max_mana=base.max_mana + (level - 1) * growth.max_mana,
            armor=base.armor + (level - 1) * growth.armor,
            damage=base.damage + (level - 1) * growth.damage,
        )

class Evoker(PlayerClass):
    CLASS_NAME = "Evoker"

    def _make_stats(self, level: int) -> Stats:
        base = Stats(max_hp=160, max_mana=200, armor=5, damage=18)
        growth = Stats(max_hp=14, max_mana=20, armor=0, damage=2)  # keep armor int for now

        return Stats(
            max_hp=base.max_hp + (level - 1) * growth.max_hp,
            max_mana=base.max_mana + (level - 1) * growth.max_mana,
            armor=base.armor + (level - 1) * growth.armor,
            damage=base.damage + (level - 1) * growth.damage,
        )
