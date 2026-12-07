from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The order to sort the results in. Valid values are ASC and DESC. By default, (ASC) task definitions are listed
    lexicographically by family name and in ascending numerical order by revision so that the newest task definitions in
    a family are listed last. Setting this parameter to DESC reverses the sort order on family name and revision. This
    is so that the newest task definitions in a family are listed first."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


SortAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    SortAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(SortAmazonEc2ContainerServiceTaskDefinitionsApi),
]
