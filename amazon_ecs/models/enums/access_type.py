from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessType(str, Enum):
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


AccessTypeOrStr: TypeAlias = Annotated[AccessType | str, open_enum_validator(AccessType)]
