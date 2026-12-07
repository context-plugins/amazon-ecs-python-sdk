from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StopType(str, Enum):
    """How you want Amazon ECS to stop the service. The valid values are ROLLBACK."""

    ABORT = "ABORT"
    ROLLBACK = "ROLLBACK"

    __str__ = str.__str__


StopTypeOrStr: TypeAlias = Annotated[StopType | str, open_enum_validator(StopType)]
