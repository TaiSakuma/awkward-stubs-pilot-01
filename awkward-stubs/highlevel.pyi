"""Stub for ``awkward.highlevel`` — ``ak.Array`` declared generic.

Array's ``__getitem__`` supports two overload families:

- Layout-ABC overloads (``LeafArray``, ``SequentialArray``, ``OptionArray``,
  ``VariantArray``) matching the Content-level abstractions in
  ``awkward.contents``.
- Type overloads (``NumpyType``, ``ListType``, ``RegularType``,
  ``OptionType``, ``UnionType``, ``UnknownType``) matching the DataShape
  semantic layer in ``awkward.types``.

Both vocabularies coexist here because the hierarchies are independent
(Layout ABCs live in ``awkward.contents``, Type classes in
``awkward.types``). Users pick whichever reads more naturally for their
code.
"""

from typing import Any, Never, overload

import numpy as np

from awkward.contents import (
    EmptyArray,
    LeafArray,
    OptionArray,
    SequentialArray,
    VariantArray,
)
from awkward.types import (
    ListType,
    NumpyType,
    OptionType,
    RegularType,
    UnionType,
    UnknownType,
)

# Record — a single record (ak.Array's element for record-typed arrays).
# Non-generic; declared here so users can subclass it with per-schema
# Literal overloads (e.g., ``class EventRecord(ak.Record)`` with
# ``__getitem__(Literal["score"]) -> np.float64``).
class Record:
    def __init__(self, data: Any) -> None: ...
    def __getitem__(self, key: Any) -> Any: ...

# Layout[T] — wraps the Array's type parameter, representing "the layout
# object of an Array typed with T". Returned by ``Array.layout``. Keeps
# the T parameter visible to the type checker so ``x.layout`` carries the
# Array's annotation forward. ``__getitem__`` overloads mirror Array's so
# ``x.layout[i]`` peels the same way as ``x[i]``.
class Layout[L]:
    # --- Layout-ABC overloads (ak.contents) ---

    @overload
    def __getitem__(self: Layout[EmptyArray], key: int) -> Never: ...
    @overload
    def __getitem__[T: np.generic](self: Layout[LeafArray[T]], key: int) -> T: ...
    @overload
    def __getitem__[C](
        self: Layout[SequentialArray[C]], key: int | slice
    ) -> Layout[C]: ...
    @overload
    def __getitem__[C1, C2](
        self: Layout[VariantArray[C1, C2]], key: int
    ) -> Layout[C1] | Layout[C2]: ...
    @overload
    def __getitem__[C1, C2, C3](
        self: Layout[VariantArray[C1, C2, C3]], key: int
    ) -> Layout[C1] | Layout[C2] | Layout[C3]: ...
    @overload
    def __getitem__[T: np.generic](
        self: Layout[OptionArray[LeafArray[T]]], key: int
    ) -> T | None: ...
    @overload
    def __getitem__[C](
        self: Layout[OptionArray[SequentialArray[C]]], key: int
    ) -> Layout[C] | None: ...

    # --- Type overloads (ak.types DataShape) ---

    @overload
    def __getitem__(self: Layout[UnknownType], key: int) -> Never: ...
    @overload
    def __getitem__[T: np.generic](self: Layout[NumpyType[T]], key: int) -> T: ...
    @overload
    def __getitem__[C](self: Layout[ListType[C]], key: int | slice) -> Layout[C]: ...
    @overload
    def __getitem__[C, N: int](
        self: Layout[RegularType[C, N]], key: int | slice
    ) -> Layout[C]: ...
    # UnionType peeled per branch. Covers 2-branch combinations over
    # {NumpyType, ListType, RegularType}; Option/Unknown branches and
    # 3+ arities fall through to the Any fallback below.
    @overload
    def __getitem__[T1: np.generic, T2: np.generic](
        self: Layout[UnionType[NumpyType[T1], NumpyType[T2]]], key: int
    ) -> T1 | T2: ...
    @overload
    def __getitem__[T: np.generic, C](
        self: Layout[UnionType[NumpyType[T], ListType[C]]], key: int
    ) -> T | Layout[C]: ...
    @overload
    def __getitem__[T: np.generic, C](
        self: Layout[UnionType[ListType[C], NumpyType[T]]], key: int
    ) -> Layout[C] | T: ...
    @overload
    def __getitem__[T: np.generic, C, N: int](
        self: Layout[UnionType[NumpyType[T], RegularType[C, N]]], key: int
    ) -> T | Layout[C]: ...
    @overload
    def __getitem__[T: np.generic, C, N: int](
        self: Layout[UnionType[RegularType[C, N], NumpyType[T]]], key: int
    ) -> Layout[C] | T: ...
    @overload
    def __getitem__[C1, C2](
        self: Layout[UnionType[ListType[C1], ListType[C2]]], key: int
    ) -> Layout[C1] | Layout[C2]: ...
    @overload
    def __getitem__[C1, C2, N: int](
        self: Layout[UnionType[ListType[C1], RegularType[C2, N]]], key: int
    ) -> Layout[C1] | Layout[C2]: ...
    @overload
    def __getitem__[C1, C2, N: int](
        self: Layout[UnionType[RegularType[C1, N], ListType[C2]]], key: int
    ) -> Layout[C1] | Layout[C2]: ...
    @overload
    def __getitem__[C1, C2, N1: int, N2: int](
        self: Layout[UnionType[RegularType[C1, N1], RegularType[C2, N2]]], key: int
    ) -> Layout[C1] | Layout[C2]: ...
    # Uncovered UnionType shapes (Option/Unknown branches, 3+ branches)
    # fall through here rather than into the Array[F] TypedRecord path.
    @overload
    def __getitem__[*Ts](self: Layout[UnionType[*Ts]], key: int) -> Any: ...
    @overload
    def __getitem__[T: np.generic](
        self: Layout[OptionType[NumpyType[T]]], key: int
    ) -> T | None: ...
    @overload
    def __getitem__[C](
        self: Layout[OptionType[ListType[C]]], key: int
    ) -> Layout[C] | None: ...
    @overload
    def __getitem__[C, N: int](
        self: Layout[OptionType[RegularType[C, N]]], key: int
    ) -> Layout[C] | None: ...

    # --- TypedRecord / fallback ---

    @overload
    def __getitem__[F](self: Layout[F], key: int) -> F: ...
    @overload
    def __getitem__(self, key: Any) -> Any: ...

class Array[L]:
    def __init__(self, data: Any) -> None: ...
    @property
    def layout(self) -> Layout[L]: ...

    # --- Layout-ABC overloads (ak.contents) ---

    @overload
    def __getitem__(self: Array[EmptyArray], key: int) -> Never: ...
    @overload
    def __getitem__[T: np.generic](self: Array[LeafArray[T]], key: int) -> T: ...
    @overload
    def __getitem__[C](
        self: Array[SequentialArray[C]], key: int | slice
    ) -> Array[C]: ...
    @overload
    def __getitem__[C1, C2](
        self: Array[VariantArray[C1, C2]], key: int
    ) -> Array[C1] | Array[C2]: ...
    @overload
    def __getitem__[C1, C2, C3](
        self: Array[VariantArray[C1, C2, C3]], key: int
    ) -> Array[C1] | Array[C2] | Array[C3]: ...
    @overload
    def __getitem__[T: np.generic](
        self: Array[OptionArray[LeafArray[T]]], key: int
    ) -> T | None: ...
    @overload
    def __getitem__[C](
        self: Array[OptionArray[SequentialArray[C]]], key: int
    ) -> Array[C] | None: ...

    # --- Type overloads (ak.types DataShape) ---

    @overload
    def __getitem__(self: Array[UnknownType], key: int) -> Never: ...
    @overload
    def __getitem__[T: np.generic](self: Array[NumpyType[T]], key: int) -> T: ...
    @overload
    def __getitem__[C](self: Array[ListType[C]], key: int | slice) -> Array[C]: ...
    @overload
    def __getitem__[C, N: int](
        self: Array[RegularType[C, N]], key: int | slice
    ) -> Array[C]: ...
    # UnionType peeled per branch. Covers 2-branch combinations over
    # {NumpyType, ListType, RegularType}; Option/Unknown branches and
    # 3+ arities fall through to the Any fallback below.
    @overload
    def __getitem__[T1: np.generic, T2: np.generic](
        self: Array[UnionType[NumpyType[T1], NumpyType[T2]]], key: int
    ) -> T1 | T2: ...
    @overload
    def __getitem__[T: np.generic, C](
        self: Array[UnionType[NumpyType[T], ListType[C]]], key: int
    ) -> T | Array[C]: ...
    @overload
    def __getitem__[T: np.generic, C](
        self: Array[UnionType[ListType[C], NumpyType[T]]], key: int
    ) -> Array[C] | T: ...
    @overload
    def __getitem__[T: np.generic, C, N: int](
        self: Array[UnionType[NumpyType[T], RegularType[C, N]]], key: int
    ) -> T | Array[C]: ...
    @overload
    def __getitem__[T: np.generic, C, N: int](
        self: Array[UnionType[RegularType[C, N], NumpyType[T]]], key: int
    ) -> Array[C] | T: ...
    @overload
    def __getitem__[C1, C2](
        self: Array[UnionType[ListType[C1], ListType[C2]]], key: int
    ) -> Array[C1] | Array[C2]: ...
    @overload
    def __getitem__[C1, C2, N: int](
        self: Array[UnionType[ListType[C1], RegularType[C2, N]]], key: int
    ) -> Array[C1] | Array[C2]: ...
    @overload
    def __getitem__[C1, C2, N: int](
        self: Array[UnionType[RegularType[C1, N], ListType[C2]]], key: int
    ) -> Array[C1] | Array[C2]: ...
    @overload
    def __getitem__[C1, C2, N1: int, N2: int](
        self: Array[UnionType[RegularType[C1, N1], RegularType[C2, N2]]], key: int
    ) -> Array[C1] | Array[C2]: ...
    # Uncovered UnionType shapes (Option/Unknown branches, 3+ branches)
    # fall through here rather than into the Array[F] TypedRecord path.
    @overload
    def __getitem__[*Ts](self: Array[UnionType[*Ts]], key: int) -> Any: ...
    @overload
    def __getitem__[T: np.generic](
        self: Array[OptionType[NumpyType[T]]], key: int
    ) -> T | None: ...
    @overload
    def __getitem__[C](
        self: Array[OptionType[ListType[C]]], key: int
    ) -> Array[C] | None: ...
    @overload
    def __getitem__[C, N: int](
        self: Array[OptionType[RegularType[C, N]]], key: int
    ) -> Array[C] | None: ...

    # --- TypedRecord schemas (counterpart to TypedDict) ---
    # For Array[F] where F is a TypedDict-derived schema (e.g., a
    # ``TypedRecordType`` subclass), integer indexing returns F itself so
    # that field access ``x[0]["field"]`` resolves via TypedDict's native
    # per-key typing. Placed after the specific-Type overloads so those
    # win for Array[NumpyType[...]] etc.
    @overload
    def __getitem__[F](self: Array[F], key: int) -> F: ...

    # --- Fallback ---

    @overload
    def __getitem__(self, key: Any) -> Any: ...
