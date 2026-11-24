from typing import Any, Callable, TypedDict

Vault = TypedDict(
    "Vault",
    {"store": Callable[[Any, Any], None], "recall": Callable[[Any], Any]},
)


def mage_counter() -> Callable[[], int]:
    call_counter = 0

    def f_mage_counter() -> int:
        nonlocal call_counter
        call_counter += 1
        return call_counter

    return f_mage_counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    def f_spell_accumulator(power: int) -> int:
        nonlocal initial_power
        initial_power += power
        return initial_power

    return f_spell_accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    return lambda item: f"{enchantment_type} {item}"


def memory_vault() -> Vault:
    vault = {}

    def store(key: Any, value: Any) -> None:
        vault[key] = value

    def recall(key: Any) -> Any:
        return vault.get(key) or "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    initial_powers = [45, 21, 20]
    power_additions = [6, 7, 15, 13, 11]
    enchantment_types = ["Dark", "Flowing", "Flaming"]
    items_to_enchant = ["Shield", "Ring", "Wand", "Cloak"]

    print("testing mage_counter...")
    first_mage_counter = mage_counter()
    second_mage_counter = mage_counter()
    print(f"first mage counter: {first_mage_counter()}")
    print(f"first mage counter: {first_mage_counter()}")
    print(f"second mage counter: {second_mage_counter()}")
    print(f"first mage counter: {first_mage_counter()}")

    initial_power = 50
    print()
    print(f"testing spell_accumulator... (initial = {initial_power})")
    accumulator = spell_accumulator(initial_power)
    for power in power_additions:
        print(f"adding {power} of power, result: {accumulator(power)}")

    print()
    print("testing enchantment_factory...")
    for enchantment_type in enchantment_types:
        print(f"testing for {enchantment_type}")
        factory = enchantment_factory(enchantment_type)
        for item in items_to_enchant:
            print(factory(item))

    vault = memory_vault()
    print()
    print("Testing memory vault...")
    print("Store 'secret' = 42")
    vault["store"]("secret", 42)
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")
