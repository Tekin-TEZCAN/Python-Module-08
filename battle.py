# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   battle.py                                           :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/09/19 13:51:22 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/19 13:52:06 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from ex0 import FlameFactory, AquaFactory, CreatureFactory


def ft_test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    print(factory.create_base().describe())
    print(factory.create_base().attack())
    print(factory.create_evolved().describe())
    print(factory.create_evolved().attack())
    print()


def ft_test_battle(creaturefactory1: CreatureFactory,
                   creaturefactory2: CreatureFactory) -> None:
    print("Testing battle")
    print(creaturefactory1.create_base().describe())
    print(" vs.")
    print(creaturefactory2.create_base().describe())
    print(" fight!")
    print(creaturefactory1.create_base().attack())
    print(creaturefactory2.create_base().attack())


def main() -> None:
    flamefactory = FlameFactory()
    aquafactory = AquaFactory()
    ft_test_factory(flamefactory)
    ft_test_factory(aquafactory)
    ft_test_battle(flamefactory, aquafactory)


if __name__ == "__main__":
    main()
