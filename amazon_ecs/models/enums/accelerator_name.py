from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceleratorName(str, Enum):
    A100 = "a100"
    INFERENTIA = "inferentia"
    K520 = "k520"
    K80 = "k80"
    M60 = "m60"
    RADEON_PRO_V520 = "radeon-pro-v520"
    T4 = "t4"
    VU9P = "vu9p"
    V100 = "v100"
    A10G = "a10g"
    H100 = "h100"
    T4G = "t4g"
    L40S = "l40s"
    L4 = "l4"

    __str__ = str.__str__


AcceleratorNameOrStr: TypeAlias = Annotated[AcceleratorName | str, open_enum_validator(AcceleratorName)]
