# Browser runtime notices

The static site redistributes the following unmodified runtime files. See the pinned download manifest in the source tree at `licenses/pyodide-runtime.json`. The build includes the corresponding notices on the site.

| Component | Version | License and source |
| --- | --- | --- |
| Pyodide | 314.0.8 | [MPL 2.0](browser/pyodide-license.txt) · [matching source, build inputs and distribution instructions](https://github.com/pyodide/pyodide/tree/314.0.8) |
| CPython and standard library | 3.14.2 | [Python Software Foundation and bundled notices](browser/cpython-license.txt) · [CPython source](https://github.com/python/cpython/tree/v3.14.2) |
| Pydantic | 2.12.5 | [MIT](browser/pydantic-license.txt) · [source](https://github.com/pydantic/pydantic/tree/v2.12.5) |
| pydantic-core | 2.41.5 | [MIT](browser/pydantic-core-license.txt) · [matching source, including its Rust dependency lock](https://github.com/pydantic/pydantic-core/tree/v2.41.5) |
| annotated-types | 0.7.0 | [MIT](browser/annotated-types-license.txt) · [distribution source](https://pypi.org/project/annotated-types/0.7.0/) |
| typing-extensions | 4.15.0 | [PSF License](browser/typing-extensions-license.txt) · [distribution source](https://pypi.org/project/typing-extensions/4.15.0/) |
| typing-inspection | 0.4.2 | [MIT](browser/typing-inspection-license.txt) · [distribution source](https://pypi.org/project/typing-inspection/0.4.2/) |

The [compiled-runtime notices](browser/compiled-runtime-notices.txt) preserve the license texts and source references for the CPython bundled libraries, Emscripten toolchain runtime, its zlib and bzip2 ports, Pyodide's pinned libffi and hiwire, liblzma, SQLite and Zstandard. The pinned runtime reports Expat 2.7.3, mpdecimal 2.5.1, SQLite 3.39.0, Zstandard 1.5.7 and zlib 1.3.1. [Pyodide build inputs](https://github.com/pyodide/pyodide/blob/314.0.8/cpython/Makefile) · [Emscripten 5.0.3 license](browser/emscripten-license.txt)

The [Rust dependency notices](browser/pydantic-core-rust-notices.txt) include the upstream crate notices scoped conservatively to the tagged Cargo lock. The WebAssembly wheel contains 24 identifiable crate/version paths, all of which match the tagged lock. The wider lock includes build and target-dependent crates. The wheel identifies Rust revision `8bab26f4f68e0e26f0bb7960be334d5b520ea452`, consistent with the Pyodide 1.93.0 toolchain pin. Source links include the corresponding compiler and standard library. [Rust source](https://github.com/rust-lang/rust/tree/8bab26f4f68e0e26f0bb7960be334d5b520ea452)
