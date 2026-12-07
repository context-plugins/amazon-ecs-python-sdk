from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsCreateManagedInstancesProviderConfiguration(str, Enum):
    """Specifies whether to propagate tags from the capacity provider to the Amazon ECS Managed Instances. When enabled,
    tags applied to the capacity provider are automatically applied to all instances launched by this provider."""

    CAPACITY_PROVIDER = "CAPACITY_PROVIDER"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsCreateManagedInstancesProviderConfigurationOrStr: TypeAlias = Annotated[
    PropagateTagsCreateManagedInstancesProviderConfiguration | str,
    open_enum_validator(PropagateTagsCreateManagedInstancesProviderConfiguration),
]
