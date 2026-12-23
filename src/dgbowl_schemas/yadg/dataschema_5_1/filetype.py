import logging
from abc import ABC
from collections.abc import Mapping
from typing import Annotated, Any, Literal

import tzlocal
from babel import Locale
from pydantic import BaseModel, Field, field_validator

from .parameters import Timestamp, Timestamps
from .stepdefaults import StepDefaults

logger = logging.getLogger(__name__)


class FileType(BaseModel, ABC, extra="forbid"):
    """Template abstract base class for parser classes."""

    filetype: str | None = None
    timezone: str | None = None
    locale: str | None = None
    encoding: str | None = None
    parameters: Any | None = None

    @field_validator("timezone")
    @classmethod
    def timezone_resolve_localtime(cls, v):
        if v == "localtime":
            v = tzlocal.get_localzone_name()
        return v

    @field_validator("locale")
    @classmethod
    def locale_validate_default(cls, v):
        if v is not None:
            v = str(Locale.parse(v))
        return v


class Example(FileType):
    class Parameters(BaseModel, extra="allow"):
        pass

    parameters: Parameters = Field(default_factory=Parameters)
    filetype: Literal["example"]


class Agilent_ch(FileType):
    filetype: Literal["agilent.ch", "agilent-ch"]

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "agilent-ch"
        ok = "agilent.ch"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v


class Agilent_dx(FileType):
    filetype: Literal["agilent.dx", "agilent-dx"]

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "agilent-dx"
        ok = "agilent.dx"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v


class Agilent_csv(FileType):
    filetype: Literal["agilent.csv"]


class Basic_csv(FileType):
    class Parameters(BaseModel, extra="forbid"):
        sep: str = ","
        """Separator of table columns."""

        strip: str | None = None
        """A :class:`str` of characters to strip from headers & data."""

        units: Mapping[str, str] | None = None
        """A :class:`dict` containing ``column: unit`` keypairs."""

        timestamp: Timestamps | None = None
        """Timestamp specification allowing calculation of Unix timestamp for
        each table row."""

    parameters: Parameters = Field(default_factory=Parameters)
    filetype: Literal["basic.csv"]


class Drycal_csv(FileType):
    filetype: Literal["drycal.csv"]


class Drycal_rtf(FileType):
    filetype: Literal["drycal.rtf"]


class Drycal_txt(FileType):
    filetype: Literal["drycal.txt"]


class EClab_mpr(FileType):
    filetype: Literal["eclab.mpr", "biologic-mpr"]

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "biologic-mpr"
        ok = "eclab.mpr"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v


class EClab_mpt(FileType):
    filetype: Literal["eclab.mpt", "biologic-mpt"]
    encoding: str | None = "windows-1252"

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "biologic-mpt"
        ok = "eclab.mpt"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v

    @field_validator("encoding")
    @classmethod
    def set_encoding(cls, encoding):
        return encoding or "windows-1252"


class EmpaLC_csv(FileType):
    filetype: Literal["empalc.csv"]


class EmpaLC_xlsx(FileType):
    filetype: Literal["empalc.xlsx"]


class EZChrom_dat(FileType):
    filetype: Literal["ezchrom.dat"]


class EZChrom_asc(FileType):
    filetype: Literal["ezchrom.asc"]
    encoding: str | None = "windows-1252"

    @field_validator("encoding")
    @classmethod
    def set_encoding(cls, encoding):
        return encoding or "windows-1252"


class FHI_csv(FileType):
    class Parameters(BaseModel, extra="forbid"):
        timestamp: Timestamps = Field(
            Timestamp(timestamp={"index": 0, "format": "%Y-%m-%d-%H-%M-%S"})
        )

    parameters: Parameters = Field(default_factory=Parameters)
    filetype: Literal["fhimcpt.csv"]


class FHI_vna(FileType):
    filetype: Literal["fhimcpt.vna"]


class Fusion_json(FileType):
    filetype: Literal["fusion.json"]


class Fusion_zip(FileType):
    filetype: Literal["fusion.zip"]


class Fusion_csv(FileType):
    filetype: Literal["fusion.csv"]


class Panalytical_xy(FileType):
    filetype: Literal["panalytical.xy"]


class Panalytical_csv(FileType):
    filetype: Literal["panalytical.csv"]


class PicoLog_tc08(FileType):
    filetype: Literal["picolog.tc08"]


class Panalytical_xrdml(FileType):
    filetype: Literal["panalytical.xrdml", "panalytical-xrdml"]

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "panalytical-xrdml"
        ok = "panalytical.xrdml"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v


class Phi_spe(FileType):
    filetype: Literal["phi.spe", "phi-spe"]

    @field_validator("filetype")
    @classmethod
    def warn_deprecated(cls, v):
        dep = "phi-spe"
        ok = "phi.spe"
        if v == dep:
            logger.warning(
                f"Using {dep!r} as a filetype alias for {ok!r} "
                "is deprecated and will stop working in DataSchema-6.0"
            )
            v = ok
        return v


class Quadstar_sac(FileType):
    filetype: Literal["quadstar.sac"]


class Tomato_json(FileType):
    filetype: Literal["tomato.json"]


class Touchstone_snp(FileType):
    filetype: Literal["touchstone.snp"]


FileTypes = Annotated[
    Agilent_ch
    | Agilent_csv
    | Agilent_dx
    | Basic_csv
    | Drycal_csv
    | Drycal_rtf
    | Drycal_txt
    | EClab_mpr
    | EClab_mpt
    | EZChrom_asc
    | EZChrom_dat
    | EmpaLC_csv
    | EmpaLC_xlsx
    | Example
    | FHI_csv
    | FHI_vna
    | Fusion_csv
    | Fusion_json
    | Fusion_zip
    | Panalytical_csv
    | Panalytical_xrdml
    | Panalytical_xy
    | Phi_spe
    | PicoLog_tc08
    | Quadstar_sac
    | Tomato_json
    | Touchstone_snp,
    Field(discriminator="filetype"),
]

FileTypeNames = Literal[
    "agilent-ch",
    "agilent-dx",
    "agilent.ch",
    "agilent.csv",
    "agilent.dx",
    "basic.csv",
    "biologic-mpr",
    "biologic-mpt",
    "drycal.csv",
    "drycal.rtf",
    "drycal.txt",
    "eclab.mpr",
    "eclab.mpt",
    "empalc.csv",
    "empalc.xlsx",
    "example",
    "ezchrom.asc",
    "ezchrom.dat",
    "fhimcpt.csv",
    "fhimcpt.vna",
    "fusion.csv",
    "fusion.json",
    "fusion.zip",
    "panalytical-xrdml",
    "panalytical.csv",
    "panalytical.xrdml",
    "panalytical.xy",
    "phi-spe",
    "phi.spe",
    "picolog.tc08",
    "quadstar.sac",
    "tomato.json",
    "touchstone.snp",
]


class ExtractorFactory(BaseModel):
    """
    Extractor factory class.

    Given an ``extractor=dict(filetype=k, ...)`` argument, attempts to determine the
    correct :class:`FileType`, parses any additionally supplied parameters for that
    :class:`FileType`, and back-fills defaults such as ``timezone``, ``locale``, and
    ``encoding``.

    The following is the current usage pattern in :mod:`yadg`:

    .. code-block::

        ftype = ExtractorFactory(extractor={"filetype": k}).extractor
    """

    extractor: FileTypes = Field(..., discriminator="filetype")

    @field_validator("extractor")
    @classmethod
    def extractor_set_defaults(cls, v):
        defaults = StepDefaults()
        if v.timezone is None:
            v.timezone = defaults.timezone
        if v.locale is None:
            v.locale = defaults.locale
        if v.encoding is None:
            v.encoding = defaults.encoding
        return v
