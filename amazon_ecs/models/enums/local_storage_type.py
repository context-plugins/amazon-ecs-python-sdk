from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocalStorageType(str, Enum):
    HDD = "hdd"
    SSD = "ssd"

    __str__ = str.__str__


LocalStorageTypeOrStr: TypeAlias = Annotated[LocalStorageType | str, open_enum_validator(LocalStorageType)]
