from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PidMode(str, Enum):
    """The PID namespace mode for the daemon. The valid values are none and shared. The default is none. If none is
    specified or no value is provided, the daemon runs with its own PID namespace, isolated from other tasks. If shared
    is specified, the daemon joins the host PID namespace, making it accessible to non-daemon tasks that use pidMode:
    "host" or other daemons that use pidMode: "shared"."""

    NONE = "none"
    SHARED = "shared"

    __str__ = str.__str__


PidModeOrStr: TypeAlias = Annotated[PidMode | str, open_enum_validator(PidMode)]
