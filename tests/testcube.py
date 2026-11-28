from unittest import TestCase
from rubik.cubes import Cube, CubieCube, Face

SOLVED = "RRRRRRRRRBBBBBBBBBWWWWWWWWWGGGGGGGGGYYYYYYYYYOOOOOOOOO"


class TestCube(TestCase):
    def test_solved_cube_is_identity_cubie_cube(self):
        cube = Cube(SOLVED)
        self.assertTrue(cube.is_solved())
        self.assertEqual(cube.to_face_cube().to_cubie_cube(), CubieCube())

    def test_transform_matches_cubie_cube_move(self):
        for face in Face:
            cube = Cube(SOLVED)
            cube.transform(face.name)
            expected = CubieCube()
            expected.move(face)
            self.assertEqual(cube.to_face_cube().to_cubie_cube(), expected, face.name)

    def test_transform_then_inverse_restores_cube(self):
        for face in Face:
            cube = Cube(SOLVED)
            cube.transform(face.name)
            self.assertFalse(cube.is_solved())
            cube.transform(face.name + "'")
            self.assertTrue(cube.is_solved())

    def test_random_cube_is_valid(self):
        for _ in range(20):
            Cube().to_face_cube().to_cubie_cube().validate()

    def test_rejects_bad_strings(self):
        with self.assertRaises(ValueError):
            Cube(SOLVED[:53])
        with self.assertRaises(ValueError):
            Cube("X" + SOLVED[1:])
