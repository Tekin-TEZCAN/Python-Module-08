# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   capacitor.py                                        :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/09/19 13:51:22 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/19 13:52:06 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import ex1


def main() -> None:
    healingcreaturefactory = ex1.HealingCreatureFactory()
    print("Testing Creature with healing capability")
    print(" base:")
    heal_base = healingcreaturefactory.create_base()
    print(heal_base.describe())
    print(heal_base.attack())
    if isinstance(heal_base, ex1.HealCapability):
        print(heal_base.heal())
    print(" evolved:")
    heal_evolved = healingcreaturefactory.create_evolved()
    print(heal_evolved.describe())
    print(heal_evolved.attack())
    if isinstance(heal_evolved, ex1.HealCapability):
        print(heal_evolved.heal())
    transformcreaturefactory = ex1.TransformCreatureFactory()
    print("Testing Creature with transform capability")
    print(" base:")
    transform_base = transformcreaturefactory.create_base()
    print(transform_base.describe())
    print(transform_base.attack())
    if isinstance(transform_base, ex1.TransformCapability):
        print(transform_base.transform())
        print(transform_base.attack())
        print(transform_base.revert())
    print(" evolved:")
    transform_evolved = transformcreaturefactory.create_evolved()
    print(transform_evolved.describe())
    print(transform_evolved.attack())
    if isinstance(transform_evolved, ex1.TransformCapability):
        print(transform_evolved.transform())
        print(transform_evolved.attack())
        print(transform_evolved.revert())


if __name__ == "__main__":
    main()
