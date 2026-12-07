from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeAmazonEc2ContainerServiceClustersApi(str, Enum):
    ATTACHMENTS = "ATTACHMENTS"
    CONFIGURATIONS = "CONFIGURATIONS"
    SETTINGS = "SETTINGS"
    STATISTICS = "STATISTICS"
    TAGS = "TAGS"

    __str__ = str.__str__


IncludeAmazonEc2ContainerServiceClustersApiOrStr: TypeAlias = Annotated[
    IncludeAmazonEc2ContainerServiceClustersApi | str, open_enum_validator(IncludeAmazonEc2ContainerServiceClustersApi)
]
