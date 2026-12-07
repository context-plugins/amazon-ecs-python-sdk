from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAmazonEc2ContainerServiceClustersApi(str, Enum):
    """The name of the cluster setting. The value is containerInsights."""

    CONTAINER_INSIGHTS = "containerInsights"

    __str__ = str.__str__


NameAmazonEc2ContainerServiceClustersApiOrStr: TypeAlias = Annotated[
    NameAmazonEc2ContainerServiceClustersApi | str, open_enum_validator(NameAmazonEc2ContainerServiceClustersApi)
]
