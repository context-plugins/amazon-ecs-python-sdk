from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsGateway(str, Enum):
    """Specifies whether the gateway propagates its tags to the infrastructure it manages."""

    NONE = "NONE"
    GATEWAY = "GATEWAY"

    __str__ = str.__str__


PropagateTagsGatewayOrStr: TypeAlias = Annotated[PropagateTagsGateway | str, open_enum_validator(PropagateTagsGateway)]
