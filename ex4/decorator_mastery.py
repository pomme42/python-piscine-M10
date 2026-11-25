import time
from typing import Any, Callable

CastSpell = Callable[["MageGuild", str, int], str]


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    def spell_timer_wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Spell completed in {round(end_time - start_time, 3)} seconds")
        return result

    return spell_timer_wrapper


def power_validator(min_power: int) -> Callable[[CastSpell], CastSpell]:
    def power_validator_decorator(func: CastSpell) -> CastSpell:
        def power_validator_wrapper(
            self: "MageGuild", spell_name: str, power: int
        ) -> str:
            if power >= min_power:
                return func(self, spell_name, power)
            return "Insufficient power for this spell"

        return power_validator_wrapper

    return power_validator_decorator


def retry_spell(
    max_attempts: int,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def retry_spell_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        def retry_spell_wrapper(*args: Any, **kwargs: Any) -> Any:
            attempt_counter = 0
            while attempt_counter < max_attempts:
                if attempt_counter != 0:
                    print(
                        "Spell failed, retrying...",
                        f"(attempt {attempt_counter}/{max_attempts})",
                    )
                try:
                    return func(*args, **kwargs)
                except Exception:
                    attempt_counter += 1
            return f"Spell casting failed after {max_attempts} attempts"

        return retry_spell_wrapper

    return retry_spell_decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for letter in name:
            if (
                not ord("a") <= ord(letter.lower()) <= ord("z")
                and letter != " "
            ):
                return False
        return True

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":

    @spell_timer
    def fireball() -> str:
        time.sleep(0.101)
        return "Result: Fireball cast!"

    @retry_spell(3)
    def failing_function() -> str:
        raise ValueError("not supposed to work")

    @retry_spell(3)
    def succeeding_function() -> str:
        return "Waaaaaaagh spelled !"

    print("Testing spell timer...")
    print(fireball())

    print()
    print("Testing retrying spell...")
    print(failing_function())
    print(succeeding_function())

    print()
    print("Testing MageGuild...")
    mage_guild = MageGuild()
    print(MageGuild.validate_mage_name("abc"))
    print(MageGuild.validate_mage_name("a5c"))
    print(mage_guild.cast_spell("Lightning", 15))
    print(mage_guild.cast_spell("Lightning", 9))
