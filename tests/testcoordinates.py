from unittest import TestCase
from rubik.cubes import CubieCube
from rubik.cubes.coordinates import (
    combination_to_coord,
    coord_to_combination,
    coord_to_orientation,
    coord_to_permutation,
    orientation_to_coord,
    parity,
    permutation_to_coord,
)

# Each coordinate's name and how many values it can take
COORDINATE_SIZES = {
    "phase_1_corner": 3**7,
    "phase_1_edge": 2**11,
    "phase_1_ud_slice": 495,  # 12 choose 4
    "phase_2_corner": 40320,  # 8!
    "phase_2_edge": 40320,  # 8!
    "phase_2_ud_slice": 24,  # 4!
}


class TestCoordinates(TestCase):
    def test_cubie_cube_round_trips(self):
        for name, size in COORDINATE_SIZES.items():
            with self.subTest(name):
                cube = CubieCube()
                for coord in range(size):
                    setattr(cube, name, coord)
                    self.assertEqual(getattr(cube, name), coord)

    def test_solved_cube_is_zero(self):
        cube = CubieCube()
        for name in COORDINATE_SIZES:
            self.assertEqual(getattr(cube, name), 0, name)

    def test_orientation_sums_to_multiple_of_base(self):
        for coord in range(3**7):
            orientations = coord_to_orientation(coord, 3, 8)
            self.assertEqual(sum(orientations) % 3, 0)
            self.assertEqual(orientation_to_coord(orientations, 3), coord)

    def test_permutation_examples(self):
        self.assertEqual(permutation_to_coord([0, 1, 2, 3]), 0)
        self.assertEqual(permutation_to_coord([3, 2, 1, 0]), 23)
        self.assertEqual(
            coord_to_permutation(23, ["a", "b", "c", "d"]), ["d", "c", "b", "a"]
        )

    def test_combination_examples(self):
        # The chosen pieces sitting in the last positions is the "solved" combination
        self.assertEqual(combination_to_coord([False] * 8 + [True] * 4), 0)
        for coord in range(495):
            is_member = coord_to_combination(coord, 12, 4)
            self.assertEqual(sum(is_member), 4)
            self.assertEqual(combination_to_coord(is_member), coord)

    def test_parity(self):
        self.assertEqual(parity([0, 1, 2, 3]), 0)
        self.assertEqual(parity([1, 0, 2, 3]), 1)
        self.assertEqual(parity([1, 2, 0, 3]), 0)  # A 3-cycle is two swaps
        self.assertEqual(parity([1, 2, 3, 0]), 1)  # A 4-cycle is three swaps
