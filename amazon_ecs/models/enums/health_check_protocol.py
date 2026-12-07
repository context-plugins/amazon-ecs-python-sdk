from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthCheckProtocol(str, Enum):
    """The protocol that the gateway uses to perform health checks. Valid values: HTTP - Health checks are performed
    over HTTP. HTTPS - Health checks are performed over HTTPS."""

    HTTP = "HTTP"
    HTTPS = "HTTPS"

    __str__ = str.__str__


HealthCheckProtocolOrStr: TypeAlias = Annotated[HealthCheckProtocol | str, open_enum_validator(HealthCheckProtocol)]
