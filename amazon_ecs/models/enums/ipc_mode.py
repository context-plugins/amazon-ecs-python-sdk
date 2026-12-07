from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpcMode(str, Enum):
    """The IPC namespace mode for the daemon. The valid values are none and shared. The default is none. If none is
    specified or no value is provided, the daemon runs with its own IPC namespace, isolated from other tasks. If shared
    is specified, the daemon joins the host IPC namespace, making it accessible to non-daemon tasks that use ipcMode:
    "host" or other daemons that use ipcMode: "shared"."""

    NONE = "none"
    SHARED = "shared"

    __str__ = str.__str__


IpcModeOrStr: TypeAlias = Annotated[IpcMode | str, open_enum_validator(IpcMode)]
