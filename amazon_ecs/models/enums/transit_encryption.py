from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitEncryption(str, Enum):
    """Determines whether to use encryption for Amazon EFS data in transit between the Amazon ECS host and the Amazon
    EFS server. Transit encryption must be turned on if Amazon EFS IAM authorization is used. If this parameter is
    omitted, the default value of DISABLED is used. For more information, see Encrypting data in transit in the Amazon
    Elastic File System User Guide."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TransitEncryptionOrStr: TypeAlias = Annotated[TransitEncryption | str, open_enum_validator(TransitEncryption)]
