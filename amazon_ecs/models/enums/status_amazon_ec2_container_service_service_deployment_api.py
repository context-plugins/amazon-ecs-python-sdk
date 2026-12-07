from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceServiceDeploymentApi(str, Enum):
    """The status of the lifecycle hook. Valid values include AWAITING_ACTION, IN_PROGRESS, SUCCEEDED, FAILED, and
    TIMED_OUT."""

    AWAITING_ACTION = "AWAITING_ACTION"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceServiceDeploymentApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceServiceDeploymentApi | str,
    open_enum_validator(StatusAmazonEc2ContainerServiceServiceDeploymentApi),
]
