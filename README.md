# rubik

A 3x3 Rubik's Cube solver written for my honors project in my Data Structures and Algorithms 
class.

## Overview

This project is primarily a web app, so it is divided into both client and server modules. 
The backend is written in Python and does most of the heavy lifting as my data structures 
class was taught in Python and the interface was originally a CLI. The frontend is built with
Next.js and Tailwind CSS, and supports light and dark mode.

The Python package lives in `rubik/` and the FastAPI app that serves the website is
`rubik/api.py`. The Next.js frontend lives in `client/`. Both deploy as one Vercel project using
[Services](https://vercel.com/docs/services), configured in `vercel.json`.

This project uses `uv` to manage dependencies for the backend and `npm` for the frontend, so you
must have both installed. To download the Python dependencies, run `uv sync`. You can then run any
command inside the project environment with `uv run`. For instance, to run an interactive session
of Python, use `uv run python`. To download the node dependencies, run `npm install` in the
`client` directory.

## Usage

To use this program, you have two interfaces: a CLI and a [website](https://rubik.arvind.me).

### CLI

The CLI simply accepts one optional argument, a 54-character string representation of the cube. 
It is made up of the 6 colors of a cube — **W**hite, **B**lue, **R**ed, **G**reen, **O**range, and 
**Y**ellow — and each character corresponds to a piece shown below.

<!-- TODO: Improve ASCII art of cube -->

```
           01 02 03
           04 05 06
           07 08 09

10 11 12   19 20 21   28 29 30   37 38 39
13 14 15   22 23 24   31 32 33   40 41 42
16 17 18   25 26 27   34 35 36   43 44 45

           46 47 48
           49 50 51
           52 53 54
```

If the 54-character cube string is not given, the program will automatically generate one from 
a randomly scrambled cube and solve that one for you. An example is shown below.

```
$ uv run rubik WRWGYBWRORYRYBGOWRBWYRRBYGRGOOYGWBOBGBGGORWWBGOYBWYYOO

    WRW
    GYB
    WRO
RYR BWY GOO GBG
YBG RRB YGW GOR
OWR YGR BOB WWB
    GOY
    BWY
    YOO

The solution requires 25 moves and took 2.03975 seconds.
F L F U B R B2 D R F U2 L2 U' L2 B2 U' F2 D L2 B2 D' R2 F2 U2 L2

    YYY
    YYY
    YYY
BBB RRR GGG OOO
BBB RRR GGG OOO
BBB RRR GGG OOO
    WWW
    WWW
    WWW
```

### Website

![Screenshot of the website](website.png)

The website allows you to color a map of a Rubik's Cube in its unsolved state. Once you are done 
filling it in, you can press the Solve button and the website will show you the cube in its solved 
state, along with the moves to solve it.

The website is made up of a frontend written using Next.js and a very simple backend written using 
FastAPI. The frontend makes an HTTP GET request when the solve button is pressed, passing a 
54-character string representation of the cube as a parameter. The backend returns a JSON 
containing the solved cube string, a list of moves, and the time it took to solve.

To use the website, click [here](https://rubik.arvind.me). If you want to run it locally,
start the API with `uv run uvicorn rubik.api:app --reload` and the frontend with `npm run dev` in
the `client` directory. In development, the frontend proxies `/api` requests to the API on port
8000. In `client`, run `npm run lint` to lint the frontend and `npm run format` to format it with
Prettier.

## Benchmarks

On my 14" M2 Pro MacBook Pro, the solver performs surprisingly well, taking about 0.22 seconds and
23 moves to solve a well-scrambled cube. Running the project in PyPy is a simple optimization 
that significantly speeds up the solver, bringing the runtime down to about 0.03 seconds. An 
implementation in a low-level language like C is an order of magnitude faster than plain Python, 
taking under 0.01 seconds to solve, which is basically instant, and it finds solutions that are 
about 2 moves shorter. Below is a more detailed breakdown of the performance, ran 100 times each 
with cubes scrambled 10, 25, and 40 times.

### Python

| Shuffles | Time    | Min Time | Max Time | Moves | Min Moves | Max Moves |
| -------- | ------- | -------- | -------- | ----- | --------- | --------- |
| 10       | 0.05495 | 0.00014  | 1.56801  | 13.76 | 5         | 25        |
| 25       | 0.18753 | 0.00048  | 1.17414  | 22.52 | 11        | 25        |
| 40       | 0.2177  | 0.0035   | 1.53391  | 23.21 | 20        | 25        |

### PyPy

| Shuffles | Time    | Min Time | Max Time | Moves | Min Moves | Max Moves |
| -------- | ------- | -------- | -------- | ----- | --------- | --------- |
| 10       | 0.00856 | 0.00039  | 0.15762  | 13.76 | 5         | 25        |
| 25       | 0.0243  | 0.0008   | 0.14059  | 22.52 | 11        | 25        |
| 40       | 0.02869 | 0.00181  | 0.23097  | 23.21 | 20        | 25        |

### [Implementation in C](https://github.com/muodov/kociemba)

| Shuffles | Time    | Min Time | Max Time | Moves | Min Moves | Max Moves |
| -------- | ------- | -------- | -------- | ----- | --------- | --------- |
| 10       | 0.00086 | 0.00023  | 0.01062  | 10.48 | 3         | 18        |
| 25       | 0.00838 | 0.00036  | 0.04257  | 20.23 | 8         | 22        |
| 40       | 0.00999 | 0.00068  | 0.04802  | 20.78 | 18        | 22        |
