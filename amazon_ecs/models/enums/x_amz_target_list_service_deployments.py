from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListServiceDeployments(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICE_DEPLOYMENTS = "AmazonEC2ContainerServiceV20141113.ListServiceDeployments"

    __str__ = str.__str__


XAmzTargetListServiceDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetListServiceDeployments | str, open_enum_validator(XAmzTargetListServiceDeployments)
]
