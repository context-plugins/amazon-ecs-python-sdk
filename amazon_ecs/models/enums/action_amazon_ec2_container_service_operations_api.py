from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonEc2ContainerServiceOperationsApi(str, Enum):
    """The action to take on the paused lifecycle hook. Valid values are: CONTINUE - Proceeds the deployment to the next
    lifecycle stage. ROLLBACK - Rolls back the deployment to the previous service revision. If no value is specified,
    the default action is CONTINUE."""

    ROLLBACK = "ROLLBACK"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


ActionAmazonEc2ContainerServiceOperationsApiOrStr: TypeAlias = Annotated[
    ActionAmazonEc2ContainerServiceOperationsApi | str,
    open_enum_validator(ActionAmazonEc2ContainerServiceOperationsApi),
]
