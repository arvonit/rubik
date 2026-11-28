import random
from unittest import TestCase
from rubik.cubes import Corner, CubieCube, Edge, Face, Tables
from rubik.cubes.cubiecube import MOVE_CUBE


def apply_moves(cube: CubieCube, moves: str) -> CubieCube:
    """
    Applies moves written in standard notation (e.g., "R U R' U'") to the cube.
    """
    for move in moves.split():
        turns = {"2": 2, "'": 3}.get(move[1:], 1)
        for _ in range(turns):
            cube.move(Face[move[0]])

    return cube


class TestMoveCube(TestCase):
    # An independent description of each clockwise quarter turn: (a, b, c, d) means the piece at
    # a moves to b, b to c, and so on. The twists are for the corners arriving at a, b, c, and d
    QUARTER_TURNS = {
        Face.U: ((Corner.URF, Corner.UFL, Corner.ULB, Corner.UBR),
                 (Edge.UR, Edge.UF, Edge.UL, Edge.UB), (0, 0, 0, 0), 0),
        Face.R: ((Corner.DFR, Corner.URF, Corner.UBR, Corner.DRB),
                 (Edge.FR, Edge.UR, Edge.BR, Edge.DR), (1, 2, 1, 2), 0),
        Face.F: ((Corner.DLF, Corner.UFL, Corner.URF, Corner.DFR),
                 (Edge.UF, Edge.FR, Edge.DF, Edge.FL), (1, 2, 1, 2), 1),
        Face.D: ((Corner.DFR, Corner.DRB, Corner.DBL, Corner.DLF),
                 (Edge.DR, Edge.DB, Edge.DL, Edge.DF), (0, 0, 0, 0), 0),
        Face.L: ((Corner.DBL, Corner.ULB, Corner.UFL, Corner.DLF),
                 (Edge.UL, Edge.FL, Edge.DL, Edge.BL), (1, 2, 1, 2), 0),
        Face.B: ((Corner.DRB, Corner.UBR, Corner.ULB, Corner.DBL),
                 (Edge.UB, Edge.BL, Edge.DB, Edge.BR), (1, 2, 1, 2), 1),
    }  # fmt: skip

    def test_matches_quarter_turn_cycles(self):
        for face, (corners, edges, twists, flip) in self.QUARTER_TURNS.items():
            expected = CubieCube()
            for i in range(4):
                expected.corner_permutations[corners[i]] = corners[i - 1]
                expected.corner_orientations[corners[i]] = twists[i]
                expected.edge_permutations[edges[i]] = edges[i - 1]
                expected.edge_orientations[edges[i]] = flip

            self.assertEqual(MOVE_CUBE[face], expected, face.name)

    def test_four_quarter_turns_are_identity(self):
        for face in Face:
            self.assertEqual(
                apply_moves(CubieCube(), f"{face.name}2 {face.name}2"), CubieCube()
            )
            self.assertNotEqual(apply_moves(CubieCube(), face.name), CubieCube())

    def test_move_then_inverse_is_identity(self):
        for face in Face:
            self.assertEqual(
                apply_moves(CubieCube(), f"{face.name} {face.name}'"), CubieCube()
            )

    def test_sexy_move_has_order_six(self):
        self.assertEqual(apply_moves(CubieCube(), "R U R' U' " * 6), CubieCube())
        self.assertNotEqual(apply_moves(CubieCube(), "R U R' U' " * 3), CubieCube())


class TestCoordinatesMatchTables(TestCase):
    """
    The move tables in tables.json were generated from the original coordinate encodings, so
    following them must give the same coordinates as moving a CubieCube directly.
    """

    @classmethod
    def setUpClass(cls):
        cls.tables = Tables()
        cls.random = random.Random(2021)

    def test_phase_1_coordinates(self):
        cube = CubieCube()
        corner = edge = ud_slice = 0

        for _ in range(500):
            face, turns = self.random.randrange(6), self.random.randrange(1, 4)
            move_num = 3 * face + turns - 1
            for _ in range(turns):
                cube.move(face)

            corner = self.tables.twist_move[corner][move_num]
            edge = self.tables.flip_move[edge][move_num]
            ud_slice = self.tables.udslice_move[ud_slice][move_num]
            self.assertEqual(
                (cube.phase_1_corner, cube.phase_1_edge, cube.phase_1_ud_slice),
                (corner, edge, ud_slice),
            )

    def test_phase_2_coordinates(self):
        cube = CubieCube()
        corner = edge = ud_slice = 0

        for _ in range(500):
            face = self.random.randrange(6)
            turns = self.random.randrange(1, 4) if face in (Face.U, Face.D) else 2
            move_num = 3 * face + turns - 1
            for _ in range(turns):
                cube.move(face)

            corner = self.tables.corner_move[corner][move_num]
            edge = self.tables.edge8_move[edge][move_num]
            ud_slice = self.tables.edge4_move[ud_slice][move_num]
            self.assertEqual(
                (cube.phase_2_corner, cube.phase_2_edge, cube.phase_2_ud_slice),
                (corner, edge, ud_slice),
            )


class TestValidate(TestCase):
    def test_valid_cubes(self):
        CubieCube().validate()
        apply_moves(CubieCube(), "R U2 F' D L2 B R' U F2").validate()

    def test_duplicate_edge(self):
        cube = CubieCube()
        cube.edge_permutations[0] = cube.edge_permutations[1]
        with self.assertRaisesRegex(ValueError, "edges exist exactly once"):
            cube.validate()

    def test_flipped_edge(self):
        cube = CubieCube()
        cube.edge_orientations[0] = 1
        with self.assertRaisesRegex(ValueError, "edge must be flipped"):
            cube.validate()

    def test_duplicate_corner(self):
        cube = CubieCube()
        cube.corner_permutations[0] = cube.corner_permutations[1]
        with self.assertRaisesRegex(ValueError, "corners exist exactly once"):
            cube.validate()

    def test_twisted_corner(self):
        cube = CubieCube()
        cube.corner_orientations[0] = 1
        with self.assertRaisesRegex(ValueError, "corner must be twisted"):
            cube.validate()

    def test_swapped_edges(self):
        cube = CubieCube()
        cube.edge_permutations[0], cube.edge_permutations[1] = Edge.UF, Edge.UR
        with self.assertRaisesRegex(ValueError, "must be swapped"):
            cube.validate()
