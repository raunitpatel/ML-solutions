import numpy as np


def create_rng(seed: int) -> np.random.Generator:
    """
    Create and return a new Generator initialized with `seed`,
    using np.random.default_rng(seed).

    Must NOT use the legacy global API (np.random.seed or
    np.random.rand and similar), and must not alter the state of
    the legacy global generator.
    """
    return np.random.default_rng(seed)


def make_independent_rngs(seed_a: int, seed_b: int) -> tuple:
    """
    Return a tuple (rng_a, rng_b) of two separate Generator objects,
    created from seed_a and seed_b respectively.

    Drawing values from one must have no effect on the values the
    other produces.
    """
    rng1 = np.random.default_rng(seed_a)
    rng2 = np.random.default_rng(seed_b)

    return (rng1, rng2)
    


def draw(rng: np.random.Generator, n: int) -> np.ndarray:
    """
    Return a 1D array of `n` random floats drawn from `rng`,
    using rng.random(n). This advances the state of `rng`.
    """
    return rng.random(n)


def reproducible_draw(seed: int, n: int) -> np.ndarray:
    """
    Create a Generator from `seed` and return a 1D array of `n`
    random floats drawn from it with rng.random(n).
    Calling this twice with the same arguments must return
    identical arrays.
    """
    rng = np.random.default_rng(seed)
    return rng.random(n)


def draw_twice(seed: int, n: int) -> tuple:
    """
    Create ONE Generator from `seed`. Draw `n` floats from it,
    then draw `n` more floats from the same Generator.
    Return the tuple (first, second).
    The two arrays must be different from each other.
    """
    rng = np.random.default_rng(seed)
    a = rng.random(n)
    b = rng.random(n)
    return (a,b)


def same_seed_same_output(seed: int, n: int) -> bool:
    """
    Create two separate Generators from the same `seed`, draw `n`
    floats from each, and return True if the two arrays are exactly
    equal, False otherwise.
    """
    rng1 = np.random.default_rng(seed)
    rng2 = np.random.default_rng(seed)

    return bool(np.array_equal(rng1.random(n), rng2.random(n)))
    


def skip_then_draw(rng: np.random.Generator, skip: int, n: int) -> np.ndarray:
    """
    Discard the next `skip` random floats from `rng`, then return
    the following `n` floats as a 1D array.

    Both the discard and the draw must be made on the `rng` that was
    passed in (not on a new generator), so the caller's `rng` is left
    advanced by skip + n draws.
    """
    rng.random(skip)
    return rng.random(n)
