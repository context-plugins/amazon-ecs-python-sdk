from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevel(str, Enum):
    """The log level of the Service Connect proxy container. Set the log level to debug to collect more detailed proxy
    logs when you troubleshoot connectivity issues between services, and set it back to info when you finish. Debug
    logging increases the volume of logs that the proxy container writes. If you don't specify a log level, the default
    is info."""

    DEBUG = "debug"
    INFO = "info"

    __str__ = str.__str__


LogLevelOrStr: TypeAlias = Annotated[LogLevel | str, open_enum_validator(LogLevel)]
