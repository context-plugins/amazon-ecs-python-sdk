from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedTerminationProtection(str, Enum):
    """The managed termination protection setting to use for the Auto Scaling group capacity provider. This determines
    whether the Auto Scaling group has managed termination protection. The default is off. When using managed
    termination protection, managed scaling must also be used otherwise managed termination protection doesn't work.
    When managed termination protection is on, Amazon ECS prevents the Amazon EC2 instances in an Auto Scaling group
    that contain tasks from being terminated during a scale-in action. The Auto Scaling group and each instance in the
    Auto Scaling group must have instance pro"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ManagedTerminationProtectionOrStr: TypeAlias = Annotated[
    ManagedTerminationProtection | str, open_enum_validator(ManagedTerminationProtection)
]
