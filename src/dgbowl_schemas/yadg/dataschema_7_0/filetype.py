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

    timezone: str | None = None
    locale: str | None = None
    encoding: str | None = None
    parameters: Any | None = None
    suffix: list[str] = []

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
    filetype: Literal["example"] = "example"


class Agilent_ch(FileType):
    filetype: Literal["agilent.ch"] = "agilent.ch"
    suffix: list[str] = [".ch"]


class Agilent_dx(FileType):
    filetype: Literal["agilent.dx"] = "agilent.dx"
    suffix: list[str] = [".dx"]


class Agilent_csv(FileType):
    filetype: Literal["agilent.csv"] = "agilent.csv"
    suffix: list[str] = [".csv"]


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
    filetype: Literal["basic.csv"] = "basic.csv"
    suffix: list[str] = [".csv"]


class Drycal_csv(FileType):
    filetype: Literal["drycal.csv"] = "drycal.csv"
    suffix: list[str] = [".csv"]


class Drycal_rtf(FileType):
    filetype: Literal["drycal.rtf"] = "drycal.rtf"
    suffix: list[str] = [".rtf"]


class Drycal_txt(FileType):
    filetype: Literal["drycal.txt"] = "drycal.txt"
    suffix: list[str] = [".txt"]


class EClab_mpr(FileType):
    filetype: Literal["eclab.mpr"] = "eclab.mpr"
    suffix: list[str] = [".mpr"]


class EClab_mpt(FileType):
    filetype: Literal["eclab.mpt"] = "eclab.mpt"
    encoding: str | None = "windows-1252"
    suffix: list[str] = [".mpt"]

    @field_validator("encoding")
    @classmethod
    def set_encoding(cls, encoding):
        return encoding or "windows-1252"


class EmpaLC_csv(FileType):
    filetype: Literal["empalc.csv"] = "empalc.csv"
    suffix: list[str] = [".csv"]


class EmpaLC_xlsx(FileType):
    filetype: Literal["empalc.xlsx"] = "empalc.xlsx"
    suffix: list[str] = [".xlsx"]


class EZChrom_dat(FileType):
    filetype: Literal["ezchrom.dat"] = "ezchrom.dat"
    suffix: list[str] = [".dat"]


class EZChrom_asc(FileType):
    filetype: Literal["ezchrom.asc"] = "ezchrom.asc"
    encoding: str | None = "windows-1252"
    suffix: list[str] = [".dat.asc"]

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
    filetype: Literal["fhimcpt.csv"] = "fhimcpt.csv"
    suffix: list[str] = [".csv"]


class FHI_vna(FileType):
    filetype: Literal["fhimcpt.vna"] = "fhimcpt.vna"
    suffix: list[str] = [".csv"]


class Fusion_json(FileType):
    filetype: Literal["fusion.json", "fusion.zip"] = "fusion.json"
    suffix: list[str] = [".fusion-data"]

    @field_validator("filetype")
    @classmethod
    def set_encoding(cls, value):
        if value == "fusion.zip":
            logger.warning(
                "Use of 'fusion.zip' filetype has been deprecated in "
                "DataSchema-7.0. Please use 'fusion.json' instead."
            )
            return "fusion.json"
        return value


class Fusion_csv(FileType):
    filetype: Literal["fusion.csv"] = "fusion.csv"
    suffix: list[str] = [".csv"]


class Panalytical_xy(FileType):
    filetype: Literal["panalytical.xy"] = "panalytical.xy"
    suffix: list[str] = [".xy"]


class Panalytical_csv(FileType):
    filetype: Literal["panalytical.csv"] = "panalytical.csv"
    suffix: list[str] = [".csv"]


class PicoLog_tc08(FileType):
    filetype: Literal["picolog.tc08"] = "picolog.tc08"
    suffix: list[str] = [".picolog"]


class Panalytical_xrdml(FileType):
    filetype: Literal["panalytical.xrdml"] = "panalytical.xrdml"
    suffix: list[str] = [".xrdml"]


class Phi_spe(FileType):
    filetype: Literal["phi.spe"] = "phi.spe"
    suffix: list[str] = [".spe"]


class Quadstar_sac(FileType):
    filetype: Literal["quadstar.sac"] = "quadstar.sac"
    suffix: list[str] = [".sac"]


class Tomato_json(FileType):
    filetype: Literal["tomato.json"] = "tomato.json"
    suffix: list[str] = [".json"]


class Touchstone_snp(FileType):
    filetype: Literal["touchstone.snp"] = "touchstone.snp"
    suffix: list[str] = [".s1p", ".s2p"]


class Yadg_json(FileType):
    filetype: Literal["yadg.json"] = "yadg.json"
    suffix: list[str] = [".json"]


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
    | Panalytical_csv
    | Panalytical_xrdml
    | Panalytical_xy
    | Phi_spe
    | PicoLog_tc08
    | Quadstar_sac
    | Tomato_json
    | Touchstone_snp
    | Yadg_json,
    Field(discriminator="filetype"),
]

FileTypeNames = Literal[
    "agilent.ch",
    "agilent.csv",
    "agilent.dx",
    "basic.csv",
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
    "panalytical.csv",
    "panalytical.xrdml",
    "panalytical.xy",
    "phi.spe",
    "picolog.tc08",
    "quadstar.sac",
    "tomato.json",
    "touchstone.snp",
    "yadg.json",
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

    extractor: FileTypes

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
