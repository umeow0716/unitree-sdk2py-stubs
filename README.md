# unitree-sdk2py-stubs

Type stubs for `unitree_sdk2py`.

This repository provides `.pyi` files for better IDE autocomplete, type hints, and static analysis when using Unitree SDK2 Python.

## Usage

Clone this repository:

```bash
git clone https://github.com/umeow0716/unitree-sdk2py-stubs.git
```

Add the cloned path to your editor or type checker.

### VS Code / Pylance

Add this to `.vscode/settings.json`:

```json
{
  "python.analysis.extraPaths": [
    "/path/to/unitree-sdk2py-stubs"
  ]
}
```

### mypy

```bash
MYPYPATH=/path/to/unitree-sdk2py-stubs mypy your_project
```

## Notes

These files are only type stubs.

They do not replace the real `unitree_sdk2py` runtime package.
You still need to install and use the official Unitree SDK2 Python package.

## Status

Work in progress.
Some generated IDL stubs may still need manual cleanup.

## License

This repository only provides type annotations for development convenience.
Please refer to the original Unitree SDK2 Python project for runtime code and license information.
