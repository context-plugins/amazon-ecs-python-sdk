from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Revision(str, Enum):
    """The revision filter to apply. Specify LAST_REGISTERED to return only the last registered revision for each daemon
    task definition family."""

    LAST_REGISTERED = "LAST_REGISTERED"

    __str__ = str.__str__


RevisionOrStr: TypeAlias = Annotated[Revision | str, open_enum_validator(Revision)]
