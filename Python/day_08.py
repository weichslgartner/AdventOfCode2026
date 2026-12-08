from aoc import get_lines


def parse_input(lines):
    return (
        lines[0].split(" ", maxsplit=1)[-1],
        int(lines[1].split(" ")[-1]),
        int(lines[2].split(" ")[-1]),
    )


def part_1(instructions):
    password, start, length = instructions[0], instructions[1], instructions[2]
    n = 1
    while start+length > len(password):
        print(password[n-1:n-1+n])
        password += ''.join(reversed(password[n-1:n-1+n]))
        print(password)
        n+=1
    return password[start-1:start-1+length]



def part_2(lines):
    pass


def main():
    lines = get_lines("input_08.txt")
    instructions = parse_input(lines)
    print("Part 1:", part_1(instructions))
    print("Part 2:", part_2(instructions))


if __name__ == "__main__":
    main()
