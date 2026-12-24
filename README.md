# foldexpr
A constant-folder for a deliberately restricted Python-expression subset: numeric literals, unary signs and `+ - * / **`. It uses Python's AST, rejects calls and unknown node types, and leaves division-by-zero expressions unfurled.

Run `python -m unittest discover -s tests -v`. This is a compiler exercise, not a sandbox for untrusted programs; do not use it as an execution service. Floating-point semantics and resource bounds differ from a production compiler. Experimental; AI assistance was used.

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
