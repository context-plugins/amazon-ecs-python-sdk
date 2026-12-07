from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceleratorManufacturer(str, Enum):
    AMAZON_WEB_SERVICES = "amazon-web-services"
    AMD = "amd"
    NVIDIA = "nvidia"
    XILINX = "xilinx"
    HABANA = "habana"

    __str__ = str.__str__


AcceleratorManufacturerOrStr: TypeAlias = Annotated[
    AcceleratorManufacturer | str, open_enum_validator(AcceleratorManufacturer)
]
