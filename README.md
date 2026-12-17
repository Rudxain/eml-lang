# `eml`-based esolang

## Emilia Dualis
A programming language inspired by:
- name: `eml`, [`ld`/`lb`](https://en.wikipedia.org/wiki/Binary_logarithm), Ada
- control-flow: FRACTRAN
- grammar: [OISC](https://en.wikipedia.org/wiki/One-instruction_set_computer) assembly
- semantics: [`eml`](https://en.wikipedia.org/wiki/User:MasterLee/EML) (from the paper "[All elementary functions from a single operator](https://arxiv.org/html/2603.21852v2)") and [FRACTRAN](https://en.wikipedia.org/wiki/FRACTRAN) but radix 2.

Affectionately called _"Emilyd"_, for short.

Why implemented in Python? because it's still experimental. I could implement it in C, for better portability, but I might want to change the semantics of the lang in a way that's hard to express in C. Also, Py is kinda portable (from a [permacomputing](https://consumerrights.wiki/w/User:Rudxain/Permacomputing) POV) already, and is fast thanks to MyPy and PyPy

BTW, [someone had the same idea as me](https://esolangs.org/wiki/List_of_ideas#:~:text=EML%20function), lol

## emli
> [!NOTE]
> (unimplemented)

stack-oriented esolang with:
- concatenative syntax
- fixed-precision real numbers
- 1 function: eml
- 1 global stack
- FRACTRAN-like control-flow

Behavior:
- when a number is found, it's pushed
- when a call is found and the top 2 frames are numbers
	- pop and pass both nums as operands/args to the fn, then push the result of the evaluation
		- if eval fails (because the 2nd arg was negative)... IDK continue or jump to start?
		- if eval succeeds, IDK?
	- otherwise ignore the call and continue
- when EOF is reached, halt

## See also
https://github.com/Inknyto/eml
