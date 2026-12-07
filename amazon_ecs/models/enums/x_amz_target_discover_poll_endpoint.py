from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDiscoverPollEndpoint(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISCOVER_POLL_ENDPOINT = "AmazonEC2ContainerServiceV20141113.DiscoverPollEndpoint"

    __str__ = str.__str__


XAmzTargetDiscoverPollEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDiscoverPollEndpoint | str, open_enum_validator(XAmzTargetDiscoverPollEndpoint)
]
