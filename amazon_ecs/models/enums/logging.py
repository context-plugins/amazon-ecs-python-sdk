from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Logging(str, Enum):
    """The log setting to use for redirecting logs for your execute command results. The following log settings are
    available. NONE: The execute command session is not logged. DEFAULT: The awslogs configuration in the task
    definition is used. If no logging parameter is specified, it defaults to this value. If no awslogs log driver is
    configured in the task definition, the output won't be logged. OVERRIDE: Specify the logging details as a part of
    logConfiguration. If the OVERRIDE logging option is specified, the logConfiguration is required."""

    NONE = "NONE"
    DEFAULT = "DEFAULT"
    OVERRIDE = "OVERRIDE"

    __str__ = str.__str__


LoggingOrStr: TypeAlias = Annotated[Logging | str, open_enum_validator(Logging)]
