import math

from aoc import get_lines


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    return (
        lines[0].split(" ", maxsplit=1)[-1],
        int(lines[1].split(" ")[-1]),
        int(lines[2].split(" ")[-1]),
    )


def min_steps(x: int) -> int:
    if x <= 0:
        return 0
    return (math.isqrt(8 * x - 1) - 1) // 2 + 1


def step_sum(n: int) -> int:
    return n * (n + 1) // 2


def search_letter(password: str, pos: int) -> str:
    if pos <= len(password):
        return password[pos - 1]

    added_chars = pos - len(password)
    step = min_steps(added_chars)

    prev_total_len = len(password) + step_sum(step - 1)
    offset = pos - prev_total_len - 1
    prev_pos = (2 * step - 1) - offset
    return search_letter(password, prev_pos)


def part_1(instructions: tuple[str, int, int]) -> str:
    password, start, length = instructions[0], instructions[1], instructions[2]
    return "".join(search_letter(password, start + i) for i in range(length))


def part_2(instructions: tuple[str, int, int]) -> str:
    password, start, length = instructions[0], instructions[1], instructions[2]
    start += 100000000000000
    return "".join(search_letter(password, start + i) for i in range(length))


def main():
    lines = get_lines("input_08.txt")
    instructions = parse_input(lines)
    print("Part 1:", part_1(instructions))
    print("Part 2:", part_2(instructions))


if __name__ == "__main__":
    main()
