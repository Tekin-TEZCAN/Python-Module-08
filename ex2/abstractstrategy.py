from abc import ABC, abstractmethod
from ex0 import Creature
from ex1 import TransformCapability, HealCapability


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if self.is_valid(creature):
            print(creature.attack())
        else:
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature"
                f" '{creature.name}' for this normal strategy")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if self.is_valid(creature):
            if isinstance(creature, TransformCapability):
                print(creature.transform())
                print(creature.attack())
                print(creature.revert())
        else:
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature"
                f" '{creature.name}' for this aggresive strategy")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if self.is_valid(creature):
            if isinstance(creature, HealCapability):
                print(creature.attack())
                print(creature.heal())
        else:
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature"
                f" '{creature.name}' for this defensive strategy")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
