from typing import TypedDict

Artifact = TypedDict("Artifact", {"name": str, "power": int, "type": str})
Mage = TypedDict("Mage", {"name": str, "power": int, "element": str})
MageStats = TypedDict(
    "MageStats", {"max_power": int, "min_power": int, "avg_power": float}
)


def artifact_sorter(artifacts: list[Artifact]) -> list[Artifact]:
    return sorted(
        artifacts, key=lambda artifact: artifact["power"], reverse=True
    )


def power_filter(mages: list[Mage], min_power: int) -> list[Mage]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[Mage]) -> MageStats:
    return {
        "max_power": max(mages, key=lambda mage: mage["power"])["power"],
        "min_power": min(mages, key=lambda mage: mage["power"])["power"],
        "avg_power": round(
            sum(map(lambda mage: mage["power"], mages)) / len(mages), 2
        ),
    }


if __name__ == "__main__":
    artifacts: list[Artifact] = [
        {"name": "Light Prism", "power": 84, "type": "focus"},
        {"name": "Storm Crown", "power": 68, "type": "focus"},
        {"name": "Storm Crown", "power": 64, "type": "focus"},
        {"name": "Water Chalice", "power": 101, "type": "accessory"},
    ]
    mages: list[Mage] = [
        {"name": "Riley", "power": 85, "element": "light"},
        {"name": "Casey", "power": 91, "element": "fire"},
        {"name": "Alex", "power": 82, "element": "water"},
        {"name": "Sage", "power": 78, "element": "ice"},
        {"name": "Alex", "power": 85, "element": "light"},
    ]
    spells = ["tornado", "fireball", "freeze", "tsunami"]

    print("Testing artifact sorter...")
    print("-- artifacts before:")
    for artifact in artifacts:
        print(artifact)
    print("-- artifacts after:")
    for artifact in artifact_sorter(artifacts):
        print(artifact)

    print()
    power = 85
    print(f"Testing power filter with power {power}...")
    print("-- mages before:")
    for mage in mages:
        print(mage)
    print("-- mages after:")
    for mage in power_filter(mages, power):
        print(mage)

    print()
    print("Testing spell transformer...")
    print("-- spells before:")
    for spell in spells:
        print(spell)
    print("-- spells after:")
    for spell in spell_transformer(spells):
        print(spell)

    print()
    print("Testing spell transformer...")
    print(mage_stats(mages))
