from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SystemControl(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The namespaced kernel parameter to set a value for."""

    value: Optional[str] = UNSET
    """The namespaced kernel parameter to set a value for. Valid IPC namespace values: "kernel.msgmax" | "kernel.msgmnb"
    | "kernel.msgmni" | "kernel.sem" | "kernel.shmall" | "kernel.shmmax" | "kernel.shmmni" | "kernel.shm_rmid_forced",
    and Sysctls that start with "fs.mqueue.*" Valid network namespace values: Sysctls that start with "net.*". Only
    namespaced Sysctls that exist within the container starting with "net.* are accepted. All of these values are
    supported by Fargate."""


class SystemControlDict(TypedDict):
    namespace: NotRequired[str]
    value: NotRequired[str]
