from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilesystemType(str, Enum):
    """The filesystem type for the volume. For volumes created from a snapshot, you must specify the same filesystem
    type that the volume was using when the snapshot was created. If there is a filesystem type mismatch, the tasks will
    fail to start. The available Linux filesystem types are ext3, ext4, and xfs. If no value is specified, the xfs
    filesystem type is used by default. The available Windows filesystem types are NTFS."""

    EXT3 = "ext3"
    EXT4 = "ext4"
    XFS = "xfs"
    NTFS = "ntfs"

    __str__ = str.__str__


FilesystemTypeOrStr: TypeAlias = Annotated[FilesystemType | str, open_enum_validator(FilesystemType)]
