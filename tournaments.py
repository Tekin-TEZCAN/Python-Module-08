# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   tournaments.py                                      :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/09/19 13:51:22 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/19 13:52:06 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from ex2 import BattleStrategy, NormalStrategy, AggressiveStrategy
from ex2 import DefensiveStrategy, InvalidStrategyError
from ex1 import TransformCreatureFactory, HealingCreatureFactory
from ex0 import AquaFactory, FlameFactory, CreatureFactory


def ft_battle(creature_tactics: list[tuple[CreatureFactory,
                                           BattleStrategy]]) -> None:
    print("[ ", end="")
    for index, tuples in enumerate(creature_tactics):
        print(
            f"({tuples[0].create_base().name}"
            f"+{tuples[1].__class__.__name__.replace('Strategy', '')})",
            end="")
        if index < len(creature_tactics) - 1:
            print(", ", end="")
    print(" ]")
    print("*** Tournament ***")
    print(f"{len(creature_tactics)} opponents involved")
    print()
    for i in range(len(creature_tactics) - 1):
        for j in range(i + 1, len(creature_tactics)):
            fighter1 = creature_tactics[i][0].create_base()
            strategy1 = creature_tactics[i][1]

            fighter2 = creature_tactics[j][0].create_base()
            strategy2 = creature_tactics[j][1]
            print("* Battle *")
            print(fighter1.describe())
            print(" vs")
            print(fighter2.describe())
            print(" now fight!")
            try:
                strategy1.act(fighter1)
                strategy2.act(fighter2)
            except InvalidStrategyError as ise:
                print(f"{ise}")
            print()


def main() -> None:
    flamefactory = FlameFactory()
    aquafactory = AquaFactory()
    healingcreaturefactory = HealingCreatureFactory()
    transformcreaturefactory = TransformCreatureFactory()
    normalstrategy = NormalStrategy()
    aggresivestrategy = AggressiveStrategy()
    defensivestrategy = DefensiveStrategy()
    tournament0 = [(flamefactory, normalstrategy),
                   (healingcreaturefactory, defensivestrategy)]
    tournament1 = [(flamefactory, aggresivestrategy),
                   (healingcreaturefactory, defensivestrategy)]
    tournament2 = [(aquafactory, normalstrategy),
                   (healingcreaturefactory, defensivestrategy),
                   (transformcreaturefactory, aggresivestrategy)]
    print("Tournament 0 (basic)")
    ft_battle(tournament0)
    print("Tournament 1 (error)")
    ft_battle(tournament1)
    print("Tournament 2 (multiple)")
    ft_battle(tournament2)


if __name__ == "__main__":
    main()
