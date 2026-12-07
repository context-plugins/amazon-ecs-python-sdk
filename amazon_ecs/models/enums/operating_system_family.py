from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystemFamily(str, Enum):
    """The operating system."""

    WINDOWS_SERVER_2019_FULL = "WINDOWS_SERVER_2019_FULL"
    WINDOWS_SERVER_2019_CORE = "WINDOWS_SERVER_2019_CORE"
    WINDOWS_SERVER_2016_FULL = "WINDOWS_SERVER_2016_FULL"
    WINDOWS_SERVER_2004_CORE = "WINDOWS_SERVER_2004_CORE"
    WINDOWS_SERVER_2022_CORE = "WINDOWS_SERVER_2022_CORE"
    WINDOWS_SERVER_2022_FULL = "WINDOWS_SERVER_2022_FULL"
    WINDOWS_SERVER_2025_CORE = "WINDOWS_SERVER_2025_CORE"
    WINDOWS_SERVER_2025_FULL = "WINDOWS_SERVER_2025_FULL"
    WINDOWS_SERVER_20_H2_CORE = "WINDOWS_SERVER_20H2_CORE"
    LINUX = "LINUX"

    __str__ = str.__str__


OperatingSystemFamilyOrStr: TypeAlias = Annotated[
    OperatingSystemFamily | str, open_enum_validator(OperatingSystemFamily)
]
