from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCapacityProvider(str, Enum):
    """The current status of the capacity provider. Only capacity providers in an ACTIVE state can be used in a cluster.
    When a capacity provider is successfully deleted, it has an INACTIVE status."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusCapacityProviderOrStr: TypeAlias = Annotated[
    StatusCapacityProvider | str, open_enum_validator(StatusCapacityProvider)
]
