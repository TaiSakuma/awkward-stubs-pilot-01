"""Examples of type annotations for record types.

Typing for record types is more involved than for other data types.
"""

from typing import Any, Literal, TypedDict, overload

import numpy as np

import awkward as ak
from awkward.types import NumpyType


class Event(TypedDict):
    """Field names and data types."""

    id: NumpyType[np.int64]
    score: NumpyType[np.float64]


class EventRecord(ak.Record):
    """Subclass of `ak.Record` with overloads for field access."""

    @overload
    def __getitem__(self, key: Literal["id"]) -> np.int64: ...
    @overload
    def __getitem__(self, key: Literal["score"]) -> np.float64: ...
    @overload
    def __getitem__(self, key: Any) -> Any: ...
    def __getitem__(self, key: Any) -> Any:  # concrete forwards to parent
        return super().__getitem__(key)


class EventArray(ak.Array[Event]):
    """Subclass of `ak.Array` with overloads for column and row access."""

    @overload
    def __getitem__(self, key: Literal["id"]) -> ak.Array[NumpyType[np.int64]]: ...
    @overload
    def __getitem__(self, key: Literal["score"]) -> ak.Array[NumpyType[np.float64]]: ...
    @overload
    def __getitem__(self, key: int) -> EventRecord: ...
    @overload
    def __getitem__(self, key: Any) -> Any: ...
    def __getitem__(self, key: Any) -> Any:  # concrete forwards to parent
        return super().__getitem__(key)


def columns() -> tuple[ak.Array[NumpyType[np.int64]], ak.Array[NumpyType[np.float64]]]:
    a = EventArray({"id": [1, 2], "score": [0.5, 0.8]})
    id = a["id"]  # Array[NumpyType[int64]]
    score = a["score"]  # Array[NumpyType[float64]]
    return id, score


def rows() -> tuple[np.int64, np.float64]:
    a = EventArray({"id": [1, 2], "score": [0.5, 0.8]})
    row = a[0]  # EventRecord
    id = row["id"]  # int64
    score = row["score"]  # float64
    return id, score


if __name__ == "__main__":
    columns()
    rows()
