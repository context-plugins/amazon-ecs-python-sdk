from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsUpdateManagedInstancesProviderConfiguration(str, Enum):
    """The updated tag propagation setting. When changed, this affects only new instances launched after the update."""

    CAPACITY_PROVIDER = "CAPACITY_PROVIDER"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsUpdateManagedInstancesProviderConfigurationOrStr: TypeAlias = Annotated[
    PropagateTagsUpdateManagedInstancesProviderConfiguration | str,
    open_enum_validator(PropagateTagsUpdateManagedInstancesProviderConfiguration),
]
