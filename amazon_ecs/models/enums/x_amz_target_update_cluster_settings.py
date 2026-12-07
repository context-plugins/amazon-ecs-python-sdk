from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateClusterSettings(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER_SETTINGS = "AmazonEC2ContainerServiceV20141113.UpdateClusterSettings"

    __str__ = str.__str__


XAmzTargetUpdateClusterSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateClusterSettings | str, open_enum_validator(XAmzTargetUpdateClusterSettings)
]
