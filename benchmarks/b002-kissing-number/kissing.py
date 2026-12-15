"""Exact integer verification of the dim-11 kissing construction."""

from __future__ import annotations

import itertools
import json
from pathlib import Path
from typing import Any


def squared_norm(v: list[int]) -> int:
    return sum(int(x) * int(x) for x in v)


def squared_distance(a: list[int], b: list[int]) -> int:
    return sum((int(x) - int(y)) * (int(x) - int(y)) for x, y in zip(a, b))


def load_vectors(path: Path) -> list[list[int]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return [[int(x) for x in row] for row in data]


def extract_vectors_from_notebook(nb_path: Path) -> list[list[int]]:
    import ast

    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    for cell in nb.get("cells", []):
        src = "".join(cell.get("source", []))
        if "sphere_centers" in src and "126140549599" in src:
            # Parse the np.array([...]) literal by extracting the list
            start = src.find("np.array(")
            if start < 0:
                raise ValueError("sphere_centers assignment not found")
            # Find matching paren for np.array(
            i = start + len("np.array(")
            depth = 1
            j = i
            while j < len(src) and depth:
                if src[j] == "(":
                    depth += 1
                elif src[j] == ")":
                    depth -= 1
                j += 1
            literal = src[i : j - 1]
            arr = ast.literal_eval(literal)
            return [[int(x) for x in row] for row in arr]
    raise ValueError("Kissing data cell not found in notebook")


def basic_checks(vectors: list[list[int]]) -> dict[str, Any]:
    n = len(vectors)
    dims = {len(v) for v in vectors}
    norms = [squared_norm(v) for v in vectors]
    unique = len({tuple(v) for v in vectors}) == n
    return {
        "count": n,
        "dimension": next(iter(dims)) if len(dims) == 1 else sorted(dims),
        "unique": unique,
        "min_squared_norm": min(norms) if norms else None,
        "max_squared_norm": max(norms) if norms else None,
        "all_nonzero": all(n > 0 for n in norms),
        "uniform_dimension_11": dims == {11},
    }


def verify_pairwise(vectors: list[list[int]]) -> dict[str, Any]:
    """Check min ||x-y||^2 >= max ||x||^2 for all distinct pairs (exact ints)."""
    max_norm = max(squared_norm(v) for v in vectors)
    pair_count = 0
    violations = []
    min_dist = None
    closest = None
    for (i, a), (j, b) in itertools.combinations(enumerate(vectors), 2):
        pair_count += 1
        d = squared_distance(a, b)
        if min_dist is None or d < min_dist:
            min_dist = d
            closest = (i, j, d)
        if d < max_norm:
            violations.append({"i": i, "j": j, "squared_distance": d, "max_norm": max_norm})
    safety = None if min_dist is None else (min_dist - max_norm)
    return {
        "pair_count": pair_count,
        "max_squared_norm": max_norm,
        "min_squared_distance": min_dist,
        "closest_pair": {"i": closest[0], "j": closest[1], "squared_distance": closest[2]}
        if closest
        else None,
        "safety_margin": safety,
        "violations": violations,
        "valid": len(violations) == 0,
    }


def angular_inner_product_check(vectors: list[list[int]], pairs_limit: int | None = None) -> dict[str, Any]:
    """Angular non-overlap: for unit vectors u,v, need <u,v> <= 1/2, i.e.
    2 <x,y>^2 <= ||x||^2 ||y||^2  is NOT the right form.

    After normalizing to unit sphere: <x/||x||, y/||y||> <= 1/2
    iff 2 <x,y> <= ||x|| ||y||  (when norms equal this is 2<x,y> <= ||x||^2).

    With possibly unequal norms, exact check: 4 <x,y>^2 <= ||x||^2 ||y||^2.
    Wait: <u,v> <= 1/2 iff 2 <x,y> <= ||x|| ||y||. Squaring both sides is valid when
    <x,y> >= 0; if <x,y> < 0 the inequality holds automatically.

    Equivalently: 4 <x,y>^2 <= ||x||^2 ||y||^2 when <x,y> > 0, else OK.
    Actually: 2 <x,y> <= ||x|| ||y||. Let s = <x,y>. If s <= 0: OK.
    If s > 0: 4 s^2 <= ||x||^2 ||y||^2.

    Note: the lemma constraint min||x-y||^2 >= max||x||^2 is stronger/different
    than pairwise 60° after normalizing each to the sphere of radius 2.
    We still report angular violations for corruption analysis as:
    after mapping to unit vectors, count pairs with <u,v> > 1/2.
    """
    norms = [squared_norm(v) for v in vectors]
    violations = []
    checked = 0
    for (i, a), (j, b) in itertools.combinations(enumerate(vectors), 2):
        checked += 1
        if pairs_limit is not None and checked > pairs_limit:
            break
        s = sum(int(x) * int(y) for x, y in zip(a, b))
        if s <= 0:
            continue
        # Compare 2s / sqrt(na*nb) > 1/2  <=>  4 s^2 > na * nb
        if 4 * s * s > norms[i] * norms[j]:
            violations.append({"i": i, "j": j, "inner": s})
    return {"checked_pairs": checked, "angular_violations": len(violations), "samples": violations[:5]}


def corrupt_coordinate(vectors: list[list[int]], i: int, coord: int, delta: int = 1) -> list[list[int]]:
    out = [list(v) for v in vectors]
    out[i][coord] = int(out[i][coord]) + delta
    return out


def count_angular_violations(vectors: list[list[int]]) -> int:
    return angular_inner_product_check(vectors)["angular_violations"]


def count_pairwise_violations(vectors: list[list[int]]) -> int:
    return len(verify_pairwise(vectors)["violations"])
