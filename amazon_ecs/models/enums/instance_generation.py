from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceGeneration(str, Enum):
    CURRENT = "current"
    PREVIOUS = "previous"

    __str__ = str.__str__


InstanceGenerationOrStr: TypeAlias = Annotated[InstanceGeneration | str, open_enum_validator(InstanceGeneration)]
