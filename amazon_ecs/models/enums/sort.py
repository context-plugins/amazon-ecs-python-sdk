from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort(str, Enum):
    """The order to sort the results. Valid values are ASC and DESC. By default (ASC), daemon task definitions are
    listed in ascending order by family name and revision number."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


SortOrStr: TypeAlias = Annotated[Sort | str, open_enum_validator(Sort)]
