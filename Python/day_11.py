import operator
from collections.abc import Callable
from dataclasses import dataclass

from aoc import get_lines, extract_all_ints


@dataclass
class Condition:
    arg: int
    op: Callable[[int, int], bool]


# acc = acc + 1 if acc > 2380
@dataclass
class Instruction:
    arg: int
    acc_is_first: bool
    op: Callable[[int, int], int] | Callable[[int, int], bool]
    condition: Condition | None


def parse_input(lines):
    instructions = []
    for line in lines:
        ints = extract_all_ints(line)
        tokens = line.split()
        acc_is_first = tokens[2] == "acc"
        op = operator.add if tokens[3] == "+" else operator.sub
        if "if" in line:
            instructions.append(
                Instruction(
                    arg=ints[0],
                    acc_is_first=acc_is_first,
                    op=op,
                    condition=Condition(
                        arg=ints[1], op=operator.gt if ">" in line else operator.lt
                    ),
                )
            )
        else:
            instructions.append(
                Instruction(
                    arg=ints[0], acc_is_first=acc_is_first, op=op, condition=None
                )
            )
    return instructions


def part_1(instructions: list[Instruction], start_value: int = 2026) -> int:
    acc = start_value
    for i, instruction in enumerate(instructions):
        first_arg = acc if instruction.acc_is_first else instruction.arg
        second_arg = instruction.arg if instruction.acc_is_first else acc
        res = instruction.op(first_arg, second_arg)
        if instruction.condition is not None:
            if instruction.condition.op(acc, instruction.condition.arg):
                prev = acc
                acc = res
                print(i+1, prev, acc)
        else:
            prev = acc
            acc = res
            print(i+1, prev, acc)
    return acc


def inverse(
    op: Callable[[int, int], int] | Callable[[int, int], bool],
) -> Callable[[int, int], int] | Callable[[int, int], bool]:
    if op == operator.add:
        return operator.sub
    elif op == operator.sub:
        return operator.add
    elif op == operator.gt:
        return operator.lt
    elif op == operator.lt:
        return operator.gt
    else:
        raise ValueError(f"Unsupported operation: {op}")


# acc = 4769 - acc if acc < 2385
def search(
    instructions: list[Instruction], value: int, step: int, conditions: list[Condition]
) -> None | list[int]:
    if step == 0:
        return 0
    # acc = acc + -359
    if instructions[step].condition is None:
        new_value = calc_prev(instructions[step], value)
        return search(
            instructions=instructions,
            value=new_value,
            step=step - 1,
            conditions=conditions.copy(),
        )
    else:
        new_value = (
            value - instructions[step].arg
            if instructions[step].acc_is_first
            else -1 * (value + instructions[step].arg)
        )
        r1 = search(
            instructions=instructions,
            value=new_value,
            step=step - 1,
            conditions=conditions.copy().append(instructions[step].condition),
        )
        new_value = value
        r2 = search(
            instructions=instructions,
            value=value,
            step=step - 1,
            conditions=conditions + [instructions[step].condition],
        )
        return r1 + r2


def calc_prev(instruction, value):
    return (
        value - instruction.arg
        if instruction.acc_is_first
        else -1 * (value + instruction.arg)
    )


def part_2(instructions: list[Instruction], target_value: int = 2026):
    return 0


def main():
    lines = get_lines("input_11_test.txt")
    instructions = parse_input(lines)
    print("Part 1:", part_1(instructions, start_value=415))
    print("Part 1:", part_1(instructions, start_value=416))
    print("Part 2:", part_2(instructions))


if __name__ == "__main__":
    main()
