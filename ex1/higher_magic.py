from typing import Callable, Protocol


class Spell(Protocol):
    def __call__(self, target: str, power: int) -> str: ...


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    return lambda target, power: (spell1(target, power), spell2(target, power))


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    return lambda target, power: base_spell(target, power * multiplier)


def conditional_caster(
    condition: Callable[[str, int], bool], spell: Spell
) -> Spell:
    return lambda target, power: (
        spell(target, power) if condition(target, power) else "Spell fizzled"
    )


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    return lambda target, power: list(
        map(lambda spell: spell(target, power), spells)
    )


if __name__ == "__main__":

    def is_power_bigger_than_ten(target: str, power: int) -> bool:
        return power > 10

    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    def fireball(target: str, power: int) -> str:
        return f"fireball deals {power} damage to {target}"

    print("Testing spell combiner...")
    combined_spell = spell_combiner(heal, fireball)
    print(f"Combined spell result: {combined_spell('dragon', 67)}")

    print()
    print("Testing power amplifier...")
    strong_fireball = power_amplifier(fireball, 3)
    print(f"Original: {fireball('dragon', 10)}")
    print(f"Amplified: {strong_fireball('dragon', 10)}")

    print()
    caster = conditional_caster(is_power_bigger_than_ten, fireball)
    print("Testing conditional caster...")
    print(f"with power lesser than 10: {caster('dragon', 9)}")
    print(f"with power bigger than 10: {caster('dragon', 11)}")

    print()
    print("Testing spell sequence...")
    sequence_spell = spell_sequence([heal, fireball])
    print(f"spell sequence result: {sequence_spell('dragon', 67)}")
