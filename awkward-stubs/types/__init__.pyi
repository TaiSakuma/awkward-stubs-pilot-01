"""Stub for ``awkward.types`` — DataShape type classes declared generic.

Parallel to ``awkward-stubs/contents/__init__.pyi`` in the sibling
``stubs/`` directory, but for the Type-based (DataShape) vocabulary.
Users annotate with ``ak.Array[ak.types.ListType[...]]``-style
expressions.
"""

from typing import Any

import numpy as np

__all__ = [
    "ListType",
    "NumpyType",
    "OptionType",
    "RecordType",
    "RegularType",
    "Type",
    "UnionType",
    "UnknownType",
]

class Type:
    def __init__(
        self,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

# Leaf types.

class UnknownType(Type):
    def __init__(
        self,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

class NumpyType[T: np.generic](Type):
    def __init__(
        self,
        primitive: str,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

# Sequential / collection types.

class ListType[C](Type):
    def __init__(
        self,
        content: Any,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

class RegularType[C, N: int](Type):
    def __init__(
        self,
        content: Any,
        size: int,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

# Option wrapper — unifies the four option layouts.

class OptionType[C](Type):
    def __init__(
        self,
        content: Any,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

# Variant (tagged union).

class UnionType[*Ts](Type):
    def __init__(
        self,
        contents: list[Any],
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...

# Record type. F is a TypedDict describing the field column layouts.
# Declared as a regular generic class (not a PEP 695 type alias) so that
# ak.types.RecordType(...) stays callable. For typed field access, cast
# the value to the TypedDict directly.

class RecordType[F](Type):
    def __init__(
        self,
        contents: list[Any],
        fields: list[str] | None = ...,
        parameters: dict[str, Any] | None = ...,
        typestr: str | None = ...,
    ) -> None: ...
