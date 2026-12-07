from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action Amazon ECS takes when the lifecycle hook times out. Valid values are: CONTINUE - Proceeds the
    deployment to the next lifecycle stage. ROLLBACK - Rolls back the deployment to the previous service revision.
    Default: ROLLBACK"""

    ROLLBACK = "ROLLBACK"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
