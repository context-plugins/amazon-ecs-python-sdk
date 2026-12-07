from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSetting(str, Enum):
    """The Amazon ECS resource name."""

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


NameSettingOrStr: TypeAlias = Annotated[NameSetting | str, open_enum_validator(NameSetting)]
