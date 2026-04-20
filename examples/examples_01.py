"""Examples of type annotations for data types in Awkward Array.

This file contains examples for `NumpyType`, `UnknownType`, `ListType`,
`RegularType`, `UnionType`, and `OptionType`.

Examples for `RecordType` are in `examples_02_record_type.py`.

How to use:
  Open this file in an editor with a static type checker (e.g. Pyright in VS
  Code) enabled. Hover over the variable to see their inferred types.
"""

from typing import Literal

import numpy as np

import awkward as ak
from awkward.types import (
    ListType,
    NumpyType,
    OptionType,
    RegularType,
    UnionType,
    UnknownType,
)


def example_numpy_type() -> np.int64:
    # The type of `a` is annotated.
    a: ak.Array[NumpyType[np.int64]] = ak.Array([1, 2, 3])

    # Hover over `x`. The type should be `int64` if correctly inferred.
    x = a[0]  # int64

    return x


def example_unknown_type() -> None:
    a: ak.Array[UnknownType] = ak.Array([])
    try:
        _ = a[0]  # Never (IndexError at runtime)
    except IndexError:
        pass


def example_list_type() -> np.int64:
    a: ak.Array[ListType[NumpyType[np.int64]]] = ak.Array([[1, 2], [3]])
    x = a[0]  # Array[NumpyType[np.int64]]
    y = x[0]  # int64
    return y


def example_regular_type() -> np.float64:
    a: ak.Array[RegularType[NumpyType[np.float64], Literal[3]]] = ak.Array(
        np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    )
    x = a[0]  # Array[NumpyType[np.float64]]
    y = x[0]  # float64
    return y


def example_union_type() -> np.float64 | ak.Array[NumpyType[np.int64]]:
    a: ak.Array[UnionType[NumpyType[np.float64], ListType[NumpyType[np.int64]]]] = (
        ak.concatenate([ak.Array([1.0, 2.0]), ak.Array([[1, 2], [3]])])
    )
    x = a[0]  # float64 | Array[NumpyType[int64]]
    return x


def example_option_type_numpy() -> np.float64 | None:
    a: ak.Array[OptionType[NumpyType[np.float64]]] = ak.Array([1.0, None, 2.0])
    x = a[0]  # float64 | None
    return x


def example_option_type_list() -> np.int32:
    a: ak.Array[OptionType[ListType[NumpyType[np.int32]]]] = ak.Array(
        [[1, 2], None, [3, 4]]
    )
    x = a[0]  # Array[NumpyType[int32]] | None
    assert x is not None  # x: Array[NumpyType[int32]]
    y = x[0]  # int32
    return y


if __name__ == "__main__":
    example_unknown_type()
    example_numpy_type()
    example_list_type()
    example_regular_type()
    example_union_type()
    example_option_type_numpy()
    example_option_type_list()
