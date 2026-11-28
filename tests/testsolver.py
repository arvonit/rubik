import random
from unittest import TestCase
from rubik.solvers import KociembaSolver
from rubik.cubes import Cube

SOLVED = "RRRRRRRRRBBBBBBBBBWWWWWWWWWGGGGGGGGGYYYYYYYYYOOOOOOOOO"


def replace(cube_str: str, changes: dict[int, str]) -> str:
    return "".join(changes.get(i, char) for i, char in enumerate(cube_str))


class TestKociembaSolver(TestCase):
    def test_solve(self):
        cube = Cube("OBBOBRBYOGYYBOOBOGOBWBWYWWGBGRRRWOORYWYRYRYGWRGWGGWRYG")
        solver = KociembaSolver(cube)
        solver.solve()
        self.assertTrue(cube.is_solved())

    def test_random_scrambles(self):
        random.seed(2021)
        for _ in range(5):
            cube = Cube(SOLVED)
            cube.randomize(40)
            solver = KociembaSolver(cube)
            solver.solve(max_length=25)

            self.assertTrue(cube.is_solved())
            self.assertLessEqual(len(solver.moves), 25)
            # Phase 2 only quarter turns U and D
            for move in solver.moves[solver.phase_1_moves_index :]:
                self.assertTrue(move[0] in "UD" or move.endswith("2"), move)

    def test_already_solved(self):
        solver = KociembaSolver(Cube(SOLVED))
        solver.solve()
        self.assertEqual(solver.moves, [])

    def test_wrong_color_count(self):
        cube = Cube(replace(SOLVED, {0: "B"}))
        with self.assertRaisesRegex(ValueError, "colors appear exactly 9 times"):
            KociembaSolver(cube)

    def test_twisted_corner(self):
        # Rotate the stickers of the UFR corner (U9, F3, R1) in place
        cube = Cube(replace(SOLVED, {8: SOLVED[27], 20: SOLVED[8], 27: SOLVED[20]}))
        with self.assertRaisesRegex(ValueError, "corner must be twisted"):
            KociembaSolver(cube)

    def test_flipped_edge(self):
        # Swap the stickers of the UF edge (U8, F2)
        cube = Cube(replace(SOLVED, {7: SOLVED[19], 19: SOLVED[7]}))
        with self.assertRaisesRegex(ValueError, "edge must be flipped"):
            KociembaSolver(cube)
