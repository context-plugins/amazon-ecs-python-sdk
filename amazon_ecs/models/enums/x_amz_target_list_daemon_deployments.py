from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDaemonDeployments(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_DEPLOYMENTS = "AmazonEC2ContainerServiceV20141113.ListDaemonDeployments"

    __str__ = str.__str__


XAmzTargetListDaemonDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetListDaemonDeployments | str, open_enum_validator(XAmzTargetListDaemonDeployments)
]
