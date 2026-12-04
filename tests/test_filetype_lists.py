"""Make sure ``FileTypes`` and ``FileTypeNames`` contain all filetypes."""

import importlib
from types import ModuleType
from typing import get_args

import pytest

MODULE_STRS = [
    "dgbowl_schemas.yadg.dataschema_5_1.filetype",
    "dgbowl_schemas.yadg.dataschema_6_0.filetype",
    "dgbowl_schemas.yadg.dataschema_7_0.filetype",
]

MODULES = [importlib.import_module(m) for m in MODULE_STRS]


def _get_classes(module: ModuleType) -> set[type]:
    base_class = module.FileType
    return {
        c
        for c in vars(module).values()
        if isinstance(c, type) and issubclass(c, base_class) and c is not base_class
    }


def _get_names(classes_real: set[type]) -> set[str]:
    """Get filetype names from FileType subclasses."""
    return {
        name
        for c in classes_real
        for name in get_args(c.model_fields["filetype"].annotation)
    }


@pytest.mark.parametrize("module", MODULES)
def test_filetypes(module: ModuleType) -> None:
    """Check `FileTypes` declares every class."""
    classes_real = _get_classes(module)

    union, _metadata = get_args(module.FileTypes)
    classes_declared = set(get_args(union))

    extra = classes_declared - classes_real
    missing = classes_real - classes_declared

    if missing or extra:
        lines = [
            f"{module.__name__}.FileTypes does not match actual classes available."
        ]
        if missing:
            lines.append(f"- missing: {', '.join(sorted(c.__name__ for c in missing))}")
        if extra:
            lines.append(f"- extra:   {', '.join(sorted(c.__name__ for c in extra))}")
        lines.append("Paste this in for FileTypes:")
        lines.append(
            "    " + "\n    | ".join(sorted(s.__name__ for s in classes_real)) + ","
        )
        pytest.fail("\n".join(lines), pytrace=False)


@pytest.mark.parametrize("module", MODULES)
def test_filetypenames(module: ModuleType) -> None:
    """Check `FileTypeNames` declares every class."""
    classes_real = _get_classes(module)
    names_real = _get_names(classes_real)
    names_declared = set(get_args(module.FileTypeNames))

    extra = names_declared - names_real
    missing = names_real - names_declared

    if missing or extra:
        lines = [
            f"{module.__name__}.FileTypeNames does not match actual classes available."
        ]
        if missing:
            lines.append(f"- missing: {', '.join(missing)}")
        if extra:
            lines.append(f"- extra:   {','.join(sorted(extra))}")
        lines.append("Paste this in for FileTypeNames:")
        lines.extend(['    "' + s + '",' for s in sorted(names_real)])
        pytest.fail("\n".join(lines), pytrace=False)
