from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VersionConsistency(str, Enum):
    """Specifies whether Amazon ECS will resolve the container image tag provided in the container definition to an
    image digest. By default, the value is enabled. If you set the value for a container as disabled, Amazon ECS will
    not resolve the provided container image tag to a digest and will use the original image URI specified in the
    container definition for deployment. For more information about container image resolution, see Container image
    resolution in the Amazon ECS Developer Guide."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


VersionConsistencyOrStr: TypeAlias = Annotated[VersionConsistency | str, open_enum_validator(VersionConsistency)]
