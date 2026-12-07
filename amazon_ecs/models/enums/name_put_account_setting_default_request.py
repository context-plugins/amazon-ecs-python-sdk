from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamePutAccountSettingDefaultRequest(str, Enum):
    """The resource name for which to modify the account setting. The following are the valid values for the account
    setting name. serviceLongArnFormat - When modified, the Amazon Resource Name (ARN) and resource ID format of the
    resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out
    account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is
    defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use
    Amazon ECS features such as resource"""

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


NamePutAccountSettingDefaultRequestOrStr: TypeAlias = Annotated[
    NamePutAccountSettingDefaultRequest | str, open_enum_validator(NamePutAccountSettingDefaultRequest)
]
