# Architecture

## Internal Dependencies

- `example/c/textutil-py-c/cas.c` -> `example/c/textutil-py-c/cas.h`
- `example/c/textutil-py-c/harness.c` -> `example/c/textutil-py-c/port.h`
- `example/c/textutil-py-c/port.c` -> `example/c/textutil-py-c/port.h`
- `example/c/textutil-py-c/port.h` -> `example/c/textutil-py-c/cas.h`
- `src/canything/bridge.py` -> `src/canything/manifest.py`
- `src/canything/cli.py` -> `src/canything/casvals.py`
- `src/canything/codec.py` -> `src/canything/casvals.py`
- `src/canything/compare.py` -> `src/canything/casvals.py`
- `src/canything/cworker.py` -> `src/canything/bridge.py`
- `src/canything/cworker.py` -> `src/canything/record.py`
- `src/canything/gate.py` -> `src/canything/bridge.py`
- `src/canything/gate.py` -> `src/canything/casvals.py`
- `src/canything/gate.py` -> `src/canything/record.py`
- `src/canything/harness.py` -> `src/canything/bridge.py`
- `src/canything/harness.py` -> `src/canything/casvals.py`
- `src/canything/harness.py` -> `src/canything/record.py`
- `src/canything/record.py` -> `src/canything/bridge.py`
- `src/canything/record.py` -> `src/canything/casvals.py`
- `src/canything/record.py` -> `src/canything/cworker.py`
- `src/canything/runtime/cas.c` -> `src/canything/runtime/cas.h`
- `tests/test_canything.py` -> `src/canything/casvals.py`

## External Imports

- `example/c/textutil-py-c/cas.c` -> math.h, stdarg.h, stdint.h, stdio.h, stdlib.h, string.h
- `example/c/textutil-py-c/cas.h` -> stddef.h, stdlib.h
- `example/c/textutil-py-c/harness.c` -> stdio.h, string.h
- `example/c/textutil-py-c/port.c` -> string.h
- `src/canything/bridge.py` -> __future__, dataclasses, json, os, pathlib, shutil
- `src/canything/casvals.py` -> __future__, json
- `src/canything/cli.py` -> __future__, argparse, json, pathlib, random, sys
- `src/canything/codec.py` -> __future__, math
- `src/canything/compare.py` -> __future__, dataclasses, hashlib, json, math, re, unicodedata
- `src/canything/cworker.py` -> __future__, ctypes, pathlib, resource, sys
- `src/canything/gate.py` -> __future__, calendar, datetime, json, pathlib, random, time
- `src/canything/generate.py` -> __future__, math, random, re
- `src/canything/harness.py` -> __future__, json, os, pathlib, resource, select, subprocess, time
- `src/canything/manifest.py` -> __future__, ast, dataclasses, os, pathlib, re
- `src/canything/record.py` -> __future__, ctypes, datetime, importlib, importlib.util, json, os, pathlib, pytest, runpy, subprocess, sys
- `src/canything/runtime/cas.c` -> math.h, stdarg.h, stdint.h, stdio.h, stdlib.h, string.h
- `src/canything/runtime/cas.h` -> stddef.h, stdlib.h
- `src/canything/selftest.py` -> __future__, contextlib, io, pathlib, shutil, tempfile
- `src/canything/worker.py` -> __future__, importlib.util, os, pathlib, resource, sys
- `tests/test_canything.py` -> canything, pathlib, pytest, sys
