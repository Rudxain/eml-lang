#!/usr/bin/env python3
from typing import Final, Literal, cast
import re
from sys import argv, exit

parser: Final = re.compile(r"^\s*(-?[01_]+)\s+(-?[01_]+)\s+([01])\s*$")

# avoid `re` lib
def parse_line(line: str) -> tuple[int, int, Literal[0,1]] | None:
	assert '\n' not in line
	m = re.match(parser, line)
	if m is None:
		return m
	operands = cast(tuple[str, str, Literal['0','1']], m.groups())
	# ideally, should allow "_ _ 0"
	return (
		int(operands[0].replace('_', '')),
		int(operands[1].replace('_', '')),
		0 if operands[2] == 0 else 1
	)

def main(args: list[str]) -> int | None:
	register = [int(args[1].replace('_', '')), int(args[2].replace('_', ''))]
	program: list[tuple[int, int, Literal[0,1]]] = []
	print(args[0])
	with open(args[0], 'r') as f:
		for line in f:
			operands = parse_line(line[0:-1])
			if operands is not None:
				program.append(operands)
	l = len(program)
	i = 0
	while i < l:
		e_p = program[i][0]
		if e_p < 0:
			e_p = register[e_p & 1]
		# maybe allow negative exponent but
		# forbid non-int registers?
		# that can still be optimized by not storing the non-int,
		# and instead replacing it by an "invalid" flag
		if e_p < 0:
			i = 0
			continue
		l_p = program[i][1]
		if l_p < 0:
			l_p = register[l_p & 1]
		if l_p < 1:
			i = 0
			continue
		register[program[i][2]] = (1 << e_p) - (l_p.bit_length() - 1)
		print(f"{register[0]:b} {register[1]:b}")
		i += 1


if __name__ == "__main__":
	exit(main(argv[1:]))
