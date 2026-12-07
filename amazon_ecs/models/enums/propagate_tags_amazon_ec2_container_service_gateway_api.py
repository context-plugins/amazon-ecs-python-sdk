from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsAmazonEc2ContainerServiceGatewayApi(str, Enum):
    """Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. The
    default is GATEWAY."""

    NONE = "NONE"
    GATEWAY = "GATEWAY"

    __str__ = str.__str__


PropagateTagsAmazonEc2ContainerServiceGatewayApiOrStr: TypeAlias = Annotated[
    PropagateTagsAmazonEc2ContainerServiceGatewayApi | str,
    open_enum_validator(PropagateTagsAmazonEc2ContainerServiceGatewayApi),
]
