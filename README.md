# foldexpr

A constant folder for a deliberately narrow arithmetic expression subset. It uses Python’s abstract syntax tree so the supported syntax is explicit instead of evaluating arbitrary source text.

## How it works

Numeric constants and names are accepted. Unary signs and +, -, *, /, and ** are supported; operations with two constant operands are folded when the result is finite and within max_abs. Calls and other AST node types raise ValueError.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
from src.fold import fold
print(fold("x + 2 * 3"))  # x + 6
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This is not a sandbox for untrusted input. Large powers can consume substantial resources before the result limit is checked, and Python floating-point behavior may differ from a target language. Division-by-zero expressions are left unfurled.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
