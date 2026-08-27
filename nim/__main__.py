from . import winner_name
import sys


def main() -> int:
    data = sys.stdin.read().strip()
    if not data:
        print("Second")
        return 0
    values = [int(part) for part in data.replace(",", " ").split()]
    print(winner_name(values))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
