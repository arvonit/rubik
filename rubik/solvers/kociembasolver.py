from time import time
from rubik.cubes import Cube
from rubik.cubes import Face
from rubik.cubes import Tables
from .solver import Solver

# Suffixes for 1, 2, and 3 clockwise quarter turns
TURN_SUFFIXES = ("", "2", "'")

# Phase 2 keeps the cube in Kociemba's subgroup, so only U and D may be quarter turned while
# R, F, L, and B are limited to half turns. Indexed by face (U, R, F, D, L, B).
PHASE_2_TURNS = ((1, 2, 3), (2,), (2,), (1, 2, 3), (2,), (2,))


class KociembaSolver(Solver):
    """
    A basic implementation of Herbert Kociemba's Two Phase algorithm. Further details, including
    the rationale behind certain design decisions of this algorithm, can be found on Kociemba's
    website (http://kociemba.org/cube.htm).
    """

    def __init__(self, cube: Cube):
        super().__init__(cube)
        self.tables = Tables()
        self.phase_1_moves_index = 0

        self._validate_colors()
        self.face_cube = self.cube.to_face_cube()
        self.cubie_cube = self.face_cube.to_cubie_cube()
        self.cubie_cube.validate()

    def solve(self, max_length: int = 25):
        """
        :param max_length: The maximum number of moves allowed in the solution
        """
        if self.cube.is_solved():
            return

        start = time()
        self.max_length = max_length
        # The face and number of clockwise quarter turns of each move in the current search path
        self.path = [(0, 0)] * max_length

        # We first run phase 1 and when it ends, phase 2 will automatically be called
        coords = (
            self.cubie_cube.phase_1_corner,
            self.cubie_cube.phase_1_edge,
            self.cubie_cube.phase_1_ud_slice,
        )
        length = self._iterative_deepening(
            self._phase_1_search, 0, coords, self._phase_1_heuristic(*coords)
        )
        if length < 0:
            raise RuntimeError("Unable to find solution.")

        self.moves = [
            Face(face).name + TURN_SUFFIXES[turns - 1]
            for face, turns in self.path[:length]
        ]

        # Apply transformations gathered from the solver
        for transformation in self.moves:
            self.cube.transform(transformation)

        if not self.cube.is_solved():
            raise RuntimeError("The cube could not be solved!")

        self.time_to_solve = round(time() - start, 5)

    def _iterative_deepening(self, search, n: int, coords: tuple, estimate: int) -> int:
        """
        Runs `search` with increasing depth limits, starting from the heuristic's lower bound
        since no shallower search can succeed. If that bound already exceeds the remaining
        moves, the range is empty and we skip the search entirely.
        """
        for depth in range(estimate, self.max_length - n + 1):
            length = search(n, depth, *coords)
            if length >= 0:
                return length

        return -1

    def _phase_1_heuristic(self, corner: int, edge: int, ud_slice: int) -> int:
        """
        This heuristic returns a lower bound on the number of moves to reach phase 2.
        """
        return max(
            self.tables.udslice_twist_prune[ud_slice, corner],
            self.tables.udslice_flip_prune[ud_slice, edge],
        )

    def _phase_1_search(
        self, n: int, depth: int, corner: int, edge: int, ud_slice: int
    ) -> int:
        """
        An implementation of the IDA* search algorithm, which is used to find the minimum number
        of moves to reduce the corner and edge orientation coordinates to 0 and the ud slice
        coordinate to 0 (i.e., the precondition to move on to phase 2). Returns the length of
        the full solution or -1 if there isn't one within `depth` more moves.
        """
        estimate = self._phase_1_heuristic(corner, edge, ud_slice)

        # If the estimated distance to complete phase 1 is 0, then we move on to phase 2
        if estimate == 0:
            self.phase_1_moves_index = n
            return self._phase_2(n)
        if estimate > depth:
            return -1

        # The range 0...5 represents the 6 main moves (U, R, F, D, L, B) in that order
        for face in range(6):
            # We don't want to turn the same face twice in a row and since opposite faces
            # commute, we only allow them in one order (e.g., U then D but not D then U)
            if n > 0 and self.path[n - 1][0] in (face, face + 3):
                continue

            # 1 => Clockwise, 2 => Clockwise twice, 3 => Counterclockwise
            for turns in range(1, 4):
                self.path[n] = (face, turns)
                move_num = 3 * face + turns - 1

                # Update phase 1 coordinates using tables and start search from next node
                length = self._phase_1_search(
                    n + 1,
                    depth - 1,
                    self.tables.twist_move[corner][move_num],
                    self.tables.flip_move[edge][move_num],
                    self.tables.udslice_move[ud_slice][move_num],
                )
                if length >= 0:
                    return length

        return -1

    def _phase_2(self, n: int) -> int:
        # Replay phase 1 on a fresh cube, since an earlier phase 2 attempt may have failed
        cubie_cube = self.face_cube.to_cubie_cube()
        for face, turns in self.path[:n]:
            for _ in range(turns):
                cubie_cube.move(face)

        coords = (
            cubie_cube.phase_2_corner,
            cubie_cube.phase_2_edge,
            cubie_cube.phase_2_ud_slice,
        )
        return self._iterative_deepening(
            self._phase_2_search, n, coords, self._phase_2_heuristic(*coords)
        )

    def _phase_2_heuristic(self, corner: int, edge: int, ud_slice: int) -> int:
        """
        This heuristic returns a lower bound on the number of moves to solve the cube.
        """
        return max(
            self.tables.edge4_corner_prune[ud_slice, corner],
            self.tables.edge4_edge8_prune[ud_slice, edge],
        )

    def _phase_2_search(
        self, n: int, depth: int, corner: int, edge: int, ud_slice: int
    ) -> int:
        estimate = self._phase_2_heuristic(corner, edge, ud_slice)

        # If the estimated distance to complete phase 2 is 0, the cube is solved after n moves
        if estimate == 0:
            return n
        if estimate > depth:
            return -1

        # The range 0...5 represents the 6 main moves (U, R, F, D, L, B) in that order
        for face in range(6):
            # We don't want to turn the same and opposite face on consecutive moves
            if n > 0 and self.path[n - 1][0] in (face, face + 3):
                continue

            # 1 => Clockwise, 2 => Clockwise twice, 3 => Counterclockwise, but we limit moves
            # to U*, D*, R2, L2, F2, B2
            for turns in PHASE_2_TURNS[face]:
                self.path[n] = (face, turns)
                move_num = 3 * face + turns - 1

                # Update phase 2 coordinates using tables and start search from next node
                length = self._phase_2_search(
                    n + 1,
                    depth - 1,
                    self.tables.corner_move[corner][move_num],
                    self.tables.edge8_move[edge][move_num],
                    self.tables.edge4_move[ud_slice][move_num],
                )
                if length >= 0:
                    return length

        return -1

    def _validate_colors(self):
        face_str = self.cube.face_str()
        if any(face_str.count(face.name) != 9 for face in Face):
            raise ValueError("Not all colors appear exactly 9 times.")
