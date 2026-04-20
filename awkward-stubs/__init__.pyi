from typing import Any

from awkward import contents as contents
from awkward import index as index
from awkward import types as types
from awkward.highlevel import Array as Array
from awkward.highlevel import Layout as Layout
from awkward.highlevel import Record as Record

# Minimal operation stubs — signatures are loose (Any) so demos that use
# the high-level API (ak.concatenate, etc.) type-check.
def concatenate(arrays: Any, axis: int = 0) -> Array[Any]: ...
