from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAmazonEc2ContainerServiceDaemonTaskDefinitionApi(str, Enum):
    """The type of the ulimit."""

    CORE = "core"
    CPU = "cpu"
    DATA = "data"
    FSIZE = "fsize"
    LOCKS = "locks"
    MEMLOCK = "memlock"
    MSGQUEUE = "msgqueue"
    NICE = "nice"
    NOFILE = "nofile"
    NPROC = "nproc"
    RSS = "rss"
    RTPRIO = "rtprio"
    RTTIME = "rttime"
    SIGPENDING = "sigpending"
    STACK = "stack"

    __str__ = str.__str__


NameAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr: TypeAlias = Annotated[
    NameAmazonEc2ContainerServiceDaemonTaskDefinitionApi | str,
    open_enum_validator(NameAmazonEc2ContainerServiceDaemonTaskDefinitionApi),
]
