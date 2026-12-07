from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDaemonDeployments(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_DEPLOYMENTS = "AmazonEC2ContainerServiceV20141113.DescribeDaemonDeployments"

    __str__ = str.__str__


XAmzTargetDescribeDaemonDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDaemonDeployments | str, open_enum_validator(XAmzTargetDescribeDaemonDeployments)
]
