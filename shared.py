# shared.py — Shared module
#
# Both Marco and Giulia contribute to this file.
# This is where you will practise the most important git skill:
# handling a MERGE CONFLICT.
#
# See Exercise 2 in README.md for the full scenario.

# ── Contributors ──────────────────────────────────────────────
# Add your name to this list when you make your first contribution!
CONTRIBUTORS = ["Marco"]


# ── Shared utilities ──────────────────────────────────────────

def greet(name: str) -> str:
    """Return a welcome message for a contributor."""
    return f"Welcome to git-tutorial, {name}! 🎉"


def running_average(numbers: list[float]) -> list[float]:
    """Return the running (cumulative) average of a list of numbers.

    Example:
        running_average([2, 4, 6]) -> [2.0, 3.0, 4.0]
    """
    if not numbers:
        return []
    result = []
    total = 0.0
    for i, x in enumerate(numbers, start=1):
        total += x
        result.append(total / i)
    return result


# ─────────────────────────────────────────────────────────────
# EXERCISE 2 — Merge conflict simulation
# ─────────────────────────────────────────────────────────────
# Follow the steps in README.md to intentionally create and then
# resolve a merge conflict in this file.
#
# When Exercise 2 is done, this comment block should be replaced
# by the function you and Marco negotiated together.
# ─────────────────────────────────────────────────────────────


if __name__ == "__main__":
    for name in CONTRIBUTORS:
        print(greet(name))

    sample = [1, 2, 3, 4, 5]
    print("Running averages of", sample, "->", running_average(sample))
