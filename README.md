# awkward-stubs-pilot-01

I listed three directions to pursue in terms of static typing in [Awkward
Array] as a [GitHub issue comment][awkward#3849-4239864907]:

1. **Type hints on the public API**
2. **Interface types for `Content` subclasses**
3. **Static types for data types**

In this pilot, I'll show a proof of concept for the third direction: **_static
types for data types._** This repo provides _type stubs_ for Awkward Array's
data types; no modification to Awkward Array itself is needed.

Awkward Array has a [strong runtime data type system][ak-doc:type] based on
[Datashape]. Data types can be represented as strings like `"var * int64"` and
corresponding type objects like `ListType(NumpyType(np.int64))`.

With the type stubs in this repo, you can annotate arrays with data type
classes. For example:

```python
a: ak.Array[ListType[NumpyType[np.int64]]] = ak.Array([[1, 2], [3]])
```

Then, editors configured with a static type checker (e.g. Pyright in VS Code)
can infer the data types when variables are hovered over.

```python
d = a[0]    # Array[NumpyType[np.int64]]
e = d[0]    # np.int64
```

[awkward array]: https://github.com/scikit-hep/awkward
[awkward#3849-4239864907]: https://github.com/scikit-hep/awkward/issues/3849#issuecomment-4239864907
[ak-doc:type]: https://awkward-array.org/doc/main/user-guide/how-to-examine-type.html
[datashape]: https://datashape.readthedocs.io/en/latest/overview.html

## How to try it out

Python 3.12+ is required.

Check out and install. For example, with `uv`:

```bash
git clone https://github.com/TaiSakuma/awkward-stubs-pilot-01.git
cd awkward-stubs-pilot-01
uv venv
source .venv/bin/activate
uv pip install -e .
```

Launch an editor. For example, for VS Code:

```bash
code .
```

Enable a static type checker in the editor (e.g., install the Pyright extension
in VS Code).

This repo contains two example files:

- [`examples_01.py`](examples/examples_01.py) for `NumpyType`, `UnknownType`,
  `ListType`, `RegularType`, `UnionType`, and `OptionType`.
- [`examples_02_record_type.py`](examples/examples_02_record_type.py) for `RecordType`.

Open them and hover over the variables to see their inferred types.
