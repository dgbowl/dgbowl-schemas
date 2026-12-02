"""Make sure ``FileTypes`` and ``FileTypeNames`` contain all filetypes."""

import importlib
from typing import get_args

import pytest

MODULE = importlib.import_module("dgbowl_schemas.yadg.dataschema_7_0.filetype")
BASE_CLASS = MODULE.FileType

CLASSES_REAL = {
    c
    for c in vars(MODULE).values()
    if isinstance(c, type) and issubclass(c, BASE_CLASS) and c is not BASE_CLASS
}

NAMES_REAL = {
    name
    for c in CLASSES_REAL
    for name in get_args(c.model_fields["filetype"].annotation)
}


def test_filetypes() -> None:
    """Check `FileTypes` declares every class."""
    union, _metadata = get_args(MODULE.FileTypes)
    classes_declared = set(get_args(union))

    extra = classes_declared - CLASSES_REAL
    missing = CLASSES_REAL - classes_declared

    if missing or extra:
        lines = ["yadg `FileTypes` does not match actual classes available."]
        if missing:
            lines.append(f"- missing: {', '.join(sorted(c.__name__ for c in missing))}")
        if extra:
            lines.append(f"- extra:   {', '.join(sorted(c.__name__ for c in extra))}")
        lines.append("Paste this in for FileTypes:")
        lines.append(
            "    " + "\n    | ".join(sorted(s.__name__ for s in CLASSES_REAL)) + ","
        )
        pytest.fail("\n".join(lines), pytrace=False)


def test_filetypenames() -> None:
    """Check `FileTypeNames` declares every class."""
    names_declared = set(get_args(MODULE.FileTypeNames))

    extra = names_declared - NAMES_REAL
    missing = NAMES_REAL - names_declared

    if missing or extra:
        lines = ["yadg `FileTypeNames` does not match actual classes available."]
        if missing:
            lines.append(f"- missing: {', '.join(missing)}")
        if extra:
            lines.append(f"- extra:   {','.join(sorted(extra))}")
        lines.append("Paste this in for FileTypeNames:")
        lines.extend(['    "' + s + '",' for s in sorted(NAMES_REAL)])
        pytest.fail("\n".join(lines), pytrace=False)
