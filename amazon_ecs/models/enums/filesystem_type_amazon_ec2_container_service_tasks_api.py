from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilesystemTypeAmazonEc2ContainerServiceTasksApi(str, Enum):
    """The Linux filesystem type for the volume. For volumes created from a snapshot, you must specify the same
    filesystem type that the volume was using when the snapshot was created. If there is a filesystem type mismatch, the
    task will fail to start. The available filesystem types are ext3, ext4, and xfs. If no value is specified, the xfs
    filesystem type is used by default."""

    EXT3 = "ext3"
    EXT4 = "ext4"
    XFS = "xfs"
    NTFS = "ntfs"

    __str__ = str.__str__


FilesystemTypeAmazonEc2ContainerServiceTasksApiOrStr: TypeAlias = Annotated[
    FilesystemTypeAmazonEc2ContainerServiceTasksApi | str,
    open_enum_validator(FilesystemTypeAmazonEc2ContainerServiceTasksApi),
]
