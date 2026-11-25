from functools import lru_cache, partial, reduce, singledispatch
from operator import add, mul
from typing import Any, Callable


def spell_reducer(spells: list[int], operation: str) -> int:
    supported_operations: dict[str, Callable[[int, int], int]] = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min,
    }
    if operation not in supported_operations or not spells:
        return 0
    return reduce(supported_operations[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[[int, str, str], str],
) -> dict[str, Callable[[str], str]]:
    return {
        "water": partial(base_enchantment, 50, "water"),
        "wind": partial(base_enchantment, 50, "wind"),
        "fire": partial(base_enchantment, 50, "fire"),
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        return -1
    if n <= 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatch(spell: Any) -> str:
        return "Unknown spell type"

    @dispatch.register
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch


if __name__ == "__main__":

    def base_enchantment(power: int, element: str, target: str) -> str:
        return f"deals {power} damage to {target} with {element}"

    spell_powers = [49, 31, 19, 33, 25, 11, 67]
    operations = ["add", "multiply", "max", "min", "67"]
    fibonacci_tests = [19, 15, 14, 67]

    print("Testing spell reducer...")
    for operation in operations:
        print(f"{operation}: {spell_reducer(spell_powers, operation)}")

    print()
    print("Testing partial enchanter...")
    partial_enchantments = partial_enchanter(base_enchantment)
    print(partial_enchantments["fire"]("dragon"))
    print(partial_enchantments["water"]("dragon"))
    print(partial_enchantments["wind"]("dragon"))

    print()
    print("Testing memoized fibonacci...")
    for number in fibonacci_tests:
        print(f"Fib({number}): {memoized_fibonacci(number)}")

    print()
    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    for value in [42, "fireball", [42, "fireball", []], int]:
        print(dispatcher(value))
