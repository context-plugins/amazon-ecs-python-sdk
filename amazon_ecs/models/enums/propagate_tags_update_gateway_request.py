from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsUpdateGatewayRequest(str, Enum):
    """Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. If you
    don't specify a value, the gateway's existing setting is unchanged."""

    NONE = "NONE"
    GATEWAY = "GATEWAY"

    __str__ = str.__str__


PropagateTagsUpdateGatewayRequestOrStr: TypeAlias = Annotated[
    PropagateTagsUpdateGatewayRequest | str, open_enum_validator(PropagateTagsUpdateGatewayRequest)
]
