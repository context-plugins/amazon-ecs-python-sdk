from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppProtocol(str, Enum):
    """The application protocol that's used for the port mapping. This parameter only applies to Service Connect. We
    recommend that you set this parameter to be consistent with the protocol that your application uses. If you set this
    parameter, Amazon ECS adds protocol-specific connection handling to the Service Connect proxy. If you set this
    parameter, Amazon ECS adds protocol-specific telemetry in the Amazon ECS console and CloudWatch. If you don't set a
    value for this parameter, then TCP is used. However, Amazon ECS doesn't add protocol-specific telemetry for TCP.
    appProtocol is immutable in a Ser"""

    HTTP = "http"
    HTTP2 = "http2"
    GRPC = "grpc"

    __str__ = str.__str__


AppProtocolOrStr: TypeAlias = Annotated[AppProtocol | str, open_enum_validator(AppProtocol)]
