from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameListAccountSettingsRequest(str, Enum):
    """The name of the account setting you want to list the settings for."""

    SERVICE_LONG_ARN_FORMAT = "serviceLongArnFormat"
    TASK_LONG_ARN_FORMAT = "taskLongArnFormat"
    CONTAINER_INSTANCE_LONG_ARN_FORMAT = "containerInstanceLongArnFormat"
    AWSVPC_TRUNKING = "awsvpcTrunking"
    CONTAINER_INSIGHTS = "containerInsights"
    FARGATE_FIPS_MODE = "fargateFIPSMode"
    TAG_RESOURCE_AUTHORIZATION = "tagResourceAuthorization"
    FARGATE_TASK_RETIREMENT_WAIT_PERIOD = "fargateTaskRetirementWaitPeriod"
    GUARD_DUTY_ACTIVATE = "guardDutyActivate"
    DEFAULT_LOG_DRIVER_MODE = "defaultLogDriverMode"
    FARGATE_EVENT_WINDOWS = "fargateEventWindows"

    __str__ = str.__str__


NameListAccountSettingsRequestOrStr: TypeAlias = Annotated[
    NameListAccountSettingsRequest | str, open_enum_validator(NameListAccountSettingsRequest)
]
