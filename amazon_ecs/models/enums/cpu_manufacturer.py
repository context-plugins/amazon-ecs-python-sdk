from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuManufacturer(str, Enum):
    INTEL = "intel"
    AMD = "amd"
    AMAZON_WEB_SERVICES = "amazon-web-services"

    __str__ = str.__str__


CpuManufacturerOrStr: TypeAlias = Annotated[CpuManufacturer | str, open_enum_validator(CpuManufacturer)]
