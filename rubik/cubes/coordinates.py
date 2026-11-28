from math import comb


def orientation_to_coord(orientations: list[int], base: int) -> int:
    """
    Reads every orientation but the last as a number in the given base. The last one is left
    out because the orientations of a valid cube always sum to a multiple of the base.
    """
    coord = 0

    for orientation in orientations[:-1]:
        coord = base * coord + orientation

    return coord


def coord_to_orientation(coord: int, base: int, count: int) -> list[int]:
    orientations = [0] * count

    for i in range(count - 2, -1, -1):
        coord, orientations[i] = divmod(coord, base)

    orientations[-1] = -sum(orientations) % base
    return orientations


def permutation_to_coord(permutation: list[int]) -> int:
    """
    Ranks a permutation in the factorial number system, where the digit for position j is how
    many pieces to its left are larger than the piece at j.
    """
    coord = 0

    for j in range(len(permutation) - 1, 0, -1):
        larger_on_left = sum(piece > permutation[j] for piece in permutation[:j])
        coord = j * (coord + larger_on_left)

    return coord


def coord_to_permutation(coord: int, pieces: list) -> list:
    """
    :param pieces: The pieces to permute, in ascending order
    """
    remaining = list(pieces)
    larger_on_left = []

    for j in range(1, len(pieces)):
        coord, digit = divmod(coord, j + 1)
        larger_on_left.append(digit)

    # Fill from the right, so the remaining pieces are always the j + 1 smallest candidates
    permutation = [None] * len(pieces)
    for j in range(len(pieces) - 1, 0, -1):
        permutation[j] = remaining.pop(j - larger_on_left[j - 1])
    permutation[0] = remaining[0]

    return permutation


def combination_to_coord(is_member: list[bool]) -> int:
    """
    Ranks which positions hold the chosen pieces, ignoring their order. A position-set where
    all chosen pieces sit at the end ranks 0.
    """
    coord = 0
    seen = 0

    for i, member in enumerate(is_member):
        if member:
            seen += 1
        elif seen > 0:
            coord += comb(i, seen - 1)

    return coord


def coord_to_combination(coord: int, n: int, k: int) -> list[bool]:
    is_member = [False] * n

    for i in range(n - 1, -1, -1):
        if k == 0:
            break

        if coord < comb(i, k - 1):
            is_member[i] = True
            k -= 1
        else:
            coord -= comb(i, k - 1)

    return is_member


def parity(permutation: list[int]) -> int:
    """
    Returns 0 if the permutation is even (an even number of swaps) and 1 if it's odd.
    """
    inversions = sum(
        permutation[i] > permutation[j]
        for j in range(len(permutation))
        for i in range(j)
    )
    return inversions % 2
