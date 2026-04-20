"""Stub for ``awkward.contents``."""

from abc import ABC
from typing import Any

import numpy as np

# Interface ABCs

class LeafArray[T: np.generic](ABC):
    def __len__(self) -> int: ...
    def __getitem__(self, key: int) -> Any: ...

class SequentialArray[C](ABC):
    def __len__(self) -> int: ...
    def __getitem__(self, key: int | slice) -> Any: ...

class MappingArray[F](ABC):
    def __len__(self) -> int: ...
    def __getitem__(self, key: str) -> Any: ...

class OptionArray[C](ABC):
    def __len__(self) -> int: ...
    def __getitem__(self, key: int) -> Any: ...

class VariantArray[*Ts](ABC):
    def __len__(self) -> int: ...
    def __getitem__(self, key: int) -> Any: ...

# Content classes

class EmptyArray(LeafArray[Any]):
    def __init__(self) -> None: ...

class NumpyArray[T: np.generic](LeafArray[T]):
    def __init__(self, data: Any) -> None: ...

class ListArray[C](SequentialArray[C]):
    def __init__(self, starts: Any, stops: Any, content: Any) -> None: ...

class ListOffsetArray[C](SequentialArray[C]):
    def __init__(self, offsets: Any, content: Any) -> None: ...

class RegularArray[C, N: int](SequentialArray[C]):
    def __init__(self, content: Any, size: int) -> None: ...

class UnionArray[*Ts](VariantArray[*Ts]):
    def __init__(self, tags: Any, index: Any, contents: list[Any]) -> None: ...

class IndexedOptionArray[C](OptionArray[C]):
    def __init__(self, index: Any, content: Any) -> None: ...

class ByteMaskedArray[C](OptionArray[C]):
    def __init__(self, mask: Any, content: Any, valid_when: bool) -> None: ...

class BitMaskedArray[C](OptionArray[C]):
    def __init__(
        self,
        mask: Any,
        content: Any,
        valid_when: bool,
        length: int,
        lsb_order: bool,
    ) -> None: ...

class UnmaskedArray[C](OptionArray[C]):
    def __init__(self, content: Any) -> None: ...

# RecordArray — non-generic constructor stub. Parameterizing it by a
# schema TypedDict wouldn't model per-field types correctly. For typed
# record access, annotate with ``ak.Array[Event]`` where ``Event`` is a
# ``TypedDict`` (see ``examples_02_record_type.py``).
class RecordArray:
    def __init__(self, contents: list[Any], fields: list[str]) -> None: ...
