from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KernelCapabilities(SdkBaseModel):
    add: Optional[list[str]] = UNSET
    """The Linux capabilities for the container that have been added to the default configuration provided by Docker.
    This parameter maps to CapAdd in the docker container create command and the --cap-add option to docker run. Tasks
    launched on Fargate only support adding the SYS_PTRACE kernel capability. Valid values: "ALL" | "AUDIT_CONTROL" |
    "AUDIT_WRITE" | "BLOCK_SUSPEND" | "CHOWN" | "DAC_OVERRIDE" | "DAC_READ_SEARCH" | "FOWNER" | "FSETID" | "IPC_LOCK" |
    "IPC_OWNER" | "KILL" | "LEASE" | "LINUX_IMMUTABLE" | "MAC_ADMIN" | "MAC_OVERRIDE" | "MKNOD" | "NET_ADMIN" |
    "NET_BIND_SERVICE" | "NET_BROADCAST"
    """

    drop: Optional[list[str]] = UNSET
    """The Linux capabilities for the container that have been removed from the default configuration provided by
    Docker. This parameter maps to CapDrop in the docker container create command and the --cap-drop option to docker
    run. Valid values: "ALL" | "AUDIT_CONTROL" | "AUDIT_WRITE" | "BLOCK_SUSPEND" | "CHOWN" | "DAC_OVERRIDE" |
    "DAC_READ_SEARCH" | "FOWNER" | "FSETID" | "IPC_LOCK" | "IPC_OWNER" | "KILL" | "LEASE" | "LINUX_IMMUTABLE" |
    "MAC_ADMIN" | "MAC_OVERRIDE" | "MKNOD" | "NET_ADMIN" | "NET_BIND_SERVICE" | "NET_BROADCAST" | "NET_RAW" | "SETFCAP"
    | "SETGID" | "SETPCAP" | "SETUID" | "SYS_ADMIN" |"""


class KernelCapabilitiesDict(TypedDict):
    add: NotRequired[list[str]]
    drop: NotRequired[list[str]]
