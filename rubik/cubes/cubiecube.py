from __future__ import annotations
from .coordinates import (
    combination_to_coord,
    coord_to_combination,
    coord_to_orientation,
    coord_to_permutation,
    orientation_to_coord,
    parity,
    permutation_to_coord,
)
from .pieces import Corner, Edge, Face

UD_SLICE_EDGES = [Edge.FR, Edge.FL, Edge.BL, Edge.BR]
OTHER_EDGES = [edge for edge in Edge if edge not in UD_SLICE_EDGES]


class CubieCube:
    def __init__(self, cp=None, co=None, ep=None, eo=None):
        """
        Any permutation or orientation that isn't given defaults to the solved cube.

        :param cp: A list of the corner permutations
        :param co: A list of the corner orientations
        :param ep: A list of the edge permutations
        :param eo: A list of the edge orientations
        """
        self.corner_permutations = list(Corner if cp is None else cp)
        self.corner_orientations = list([0] * len(Corner) if co is None else co)
        self.edge_permutations = list(Edge if ep is None else ep)
        self.edge_orientations = list([0] * len(Edge) if eo is None else eo)

    def __eq__(self, other) -> bool:
        return isinstance(other, CubieCube) and vars(self) == vars(other)

    def corner_multiply(self, other: CubieCube):
        """
        Applies the corner part of `other`. Both cubes use "is replaced by" notation, so the
        corner that ends up at position i is the one `other` pulls from position cp[i].
        """
        sources = other.corner_permutations
        self.corner_orientations = [
            (self.corner_orientations[source] + twist) % 3
            for source, twist in zip(sources, other.corner_orientations)
        ]
        self.corner_permutations = [
            self.corner_permutations[source] for source in sources
        ]

    def edge_multiply(self, other: CubieCube):
        sources = other.edge_permutations
        self.edge_orientations = [
            (self.edge_orientations[source] + flip) % 2
            for source, flip in zip(sources, other.edge_orientations)
        ]
        self.edge_permutations = [self.edge_permutations[source] for source in sources]

    def multiply(self, other: CubieCube):
        self.corner_multiply(other)
        self.edge_multiply(other)

    def move(self, move_num: int):
        """
        Applies one of the 6 main moves to the cube.
        """
        self.multiply(MOVE_CUBE[move_num])

    # COORDINATES NEEDED FOR KOCIEMBA ALGORITHM

    @property
    def phase_1_corner(self) -> int:
        """
        Get the corner orientation coordinate of this cube. This is needed for phase 1 of the
        kociemba algorithm.
        """
        return orientation_to_coord(self.corner_orientations, 3)

    @phase_1_corner.setter
    def phase_1_corner(self, new: int):
        self.corner_orientations = coord_to_orientation(new, 3, len(Corner))

    @property
    def phase_1_edge(self) -> int:
        """
        Get the edge orientation coordinate of this cube. This is needed for phase 1 of the
        kociemba algorithm.
        """
        return orientation_to_coord(self.edge_orientations, 2)

    @phase_1_edge.setter
    def phase_1_edge(self, new: int):
        self.edge_orientations = coord_to_orientation(new, 2, len(Edge))

    @property
    def phase_1_ud_slice(self) -> int:
        """
        Get the UD slice coordinate of this cube. This is determined by the positions of the 4
        UD slice edges (FR, FL, BL, BR), but not their order. This is needed for phase 1 of the
        kociemba algorithm.
        """
        return combination_to_coord(
            [edge in UD_SLICE_EDGES for edge in self.edge_permutations]
        )

    @phase_1_ud_slice.setter
    def phase_1_ud_slice(self, new: int):
        # The coordinate only says which positions hold UD slice edges. Walking the positions
        # left to right, each one takes the next unused edge from its group (FR, FL, BL, BR for
        # slice positions and UR...DB for the rest), so each group stays in ascending order
        slice_edges = iter(UD_SLICE_EDGES)
        other_edges = iter(OTHER_EDGES)
        self.edge_permutations = [
            next(slice_edges) if is_slice else next(other_edges)
            for is_slice in coord_to_combination(new, len(Edge), len(UD_SLICE_EDGES))
        ]

    @property
    def phase_2_corner(self) -> int:
        """
        Get the corner permutation coordinate of this cube. This is needed for phase 2 of the
        kociemba algorithm.
        """
        return permutation_to_coord(self.corner_permutations)

    @phase_2_corner.setter
    def phase_2_corner(self, new: int):
        self.corner_permutations = coord_to_permutation(new, list(Corner))

    @property
    def phase_2_edge(self) -> int:
        """
        Get the phase 2 edge permutation coordinate of this cube. This is determined by the
        permutations of the 8 edges not inside the UD slice. This is needed for phase 2 of the
        kociemba algorithm.
        """
        return permutation_to_coord(self.edge_permutations[:8])

    @phase_2_edge.setter
    def phase_2_edge(self, new: int):
        self.edge_permutations[:8] = coord_to_permutation(new, OTHER_EDGES)

    @property
    def phase_2_ud_slice(self) -> int:
        """
        Get the phase 2 UD slice coordinate of this cube. This is determined by the permutations
        of the 4 UD slice edges. This is needed for phase 2 of the kociemba algorithm.
        """
        return permutation_to_coord(self.edge_permutations[8:])

    @phase_2_ud_slice.setter
    def phase_2_ud_slice(self, new: int):
        self.edge_permutations[8:] = coord_to_permutation(new, UD_SLICE_EDGES)

    # FUNCTIONS TO DETERMINE THE VALIDITY OF CUBE

    @property
    def corner_parity(self) -> int:
        return parity(self.corner_permutations)

    @property
    def edge_parity(self) -> int:
        return parity(self.edge_permutations)

    def validate(self):
        """
        Raises a `ValueError` describing the first reason this cube can't be solved.
        """
        if sorted(self.edge_permutations) != list(Edge):
            raise ValueError("Not all edges exist exactly once.")
        if sum(self.edge_orientations) % 2 != 0:
            raise ValueError("One edge must be flipped.")
        if sorted(self.corner_permutations) != list(Corner):
            raise ValueError("Not all corners exist exactly once.")
        if sum(self.corner_orientations) % 3 != 0:
            raise ValueError("One corner must be twisted.")
        if self.edge_parity != self.corner_parity:
            raise ValueError("Two corners or edges must be swapped.")


# The 6 clockwise quarter turns in Kociemba's "is replaced by" notation, which are needed for
# generating the move tables (see http://kociemba.org/math/cubielevel.htm). For instance, cpU
# says that after a U turn, the URF position holds the corner that was at UBR.
# fmt: off
MOVE_CUBE = {
    Face.U: CubieCube(
        [Corner.UBR, Corner.URF, Corner.UFL, Corner.ULB,
         Corner.DFR, Corner.DLF, Corner.DBL, Corner.DRB],  # cpU
        [0, 0, 0, 0, 0, 0, 0, 0],  # coU
        [Edge.UB, Edge.UR, Edge.UF, Edge.UL, Edge.DR, Edge.DF,
         Edge.DL, Edge.DB, Edge.FR, Edge.FL, Edge.BL, Edge.BR],  # epU
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # eoU
    ),
    Face.R: CubieCube(
        [Corner.DFR, Corner.UFL, Corner.ULB, Corner.URF,
         Corner.DRB, Corner.DLF, Corner.DBL, Corner.UBR],  # cpR
        [2, 0, 0, 1, 1, 0, 0, 2],  # coR
        [Edge.FR, Edge.UF, Edge.UL, Edge.UB, Edge.BR, Edge.DF,
         Edge.DL, Edge.DB, Edge.DR, Edge.FL, Edge.BL, Edge.UR],  # epR
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # eoR
    ),
    Face.F: CubieCube(
        [Corner.UFL, Corner.DLF, Corner.ULB, Corner.UBR,
         Corner.URF, Corner.DFR, Corner.DBL, Corner.DRB],  # cpF
        [1, 2, 0, 0, 2, 1, 0, 0],  # coF
        [Edge.UR, Edge.FL, Edge.UL, Edge.UB, Edge.DR, Edge.FR,
         Edge.DL, Edge.DB, Edge.UF, Edge.DF, Edge.BL, Edge.BR],  # epF
        [0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0],  # eoF
    ),
    Face.D: CubieCube(
        [Corner.URF, Corner.UFL, Corner.ULB, Corner.UBR,
         Corner.DLF, Corner.DBL, Corner.DRB, Corner.DFR],  # cpD
        [0, 0, 0, 0, 0, 0, 0, 0],  # coD
        [Edge.UR, Edge.UF, Edge.UL, Edge.UB, Edge.DF, Edge.DL,
         Edge.DB, Edge.DR, Edge.FR, Edge.FL, Edge.BL, Edge.BR],  # epD
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # eoD
    ),
    Face.L: CubieCube(
        [Corner.URF, Corner.ULB, Corner.DBL, Corner.UBR,
         Corner.DFR, Corner.UFL, Corner.DLF, Corner.DRB],  # cpL
        [0, 1, 2, 0, 0, 2, 1, 0],  # coL
        [Edge.UR, Edge.UF, Edge.BL, Edge.UB, Edge.DR, Edge.DF,
         Edge.FL, Edge.DB, Edge.FR, Edge.UL, Edge.DL, Edge.BR],  # epL
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # eoL
    ),
    Face.B: CubieCube(
        [Corner.URF, Corner.UFL, Corner.UBR, Corner.DRB,
         Corner.DFR, Corner.DLF, Corner.ULB, Corner.DBL],  # cpB
        [0, 0, 1, 2, 0, 0, 2, 1],  # coB
        [Edge.UR, Edge.UF, Edge.UL, Edge.BR, Edge.DR, Edge.DF,
         Edge.DL, Edge.BL, Edge.FR, Edge.FL, Edge.UB, Edge.DB],  # epB
        [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1],  # eoB
    ),
}
# fmt: on
