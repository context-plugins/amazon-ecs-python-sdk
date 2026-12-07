from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Permission(str, Enum):
    READ = "read"
    WRITE = "write"
    MKNOD = "mknod"

    __str__ = str.__str__


PermissionOrStr: TypeAlias = Annotated[Permission | str, open_enum_validator(Permission)]
