from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Tmpfs(SdkBaseModel):
    container_path: str = Field(alias="containerPath")
    """The absolute file path where the tmpfs volume is to be mounted."""

    size: int
    """The maximum size (in MiB) of the tmpfs volume."""

    mount_options: Optional[list[str]] = Field(default=UNSET, alias="mountOptions")
    """The list of tmpfs volume mount options. Valid values: "defaults" | "ro" | "rw" | "suid" | "nosuid" | "dev" |
    "nodev" | "exec" | "noexec" | "sync" | "async" | "dirsync" | "remount" | "mand" | "nomand" | "atime" | "noatime" |
    "diratime" | "nodiratime" | "bind" | "rbind" | "unbindable" | "runbindable" | "private" | "rprivate" | "shared" |
    "rshared" | "slave" | "rslave" | "relatime" | "norelatime" | "strictatime" | "nostrictatime" | "mode" | "uid" |
    "gid" | "nr_inodes" | "nr_blocks" | "mpol"
    """


class TmpfsDict(TypedDict):
    container_path: str
    size: int
    mount_options: NotRequired[list[str]]
