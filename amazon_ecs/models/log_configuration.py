from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_driver import LogDriverOrStr
from .secret import Secret, SecretDict


class LogConfiguration(SdkBaseModel):
    log_driver: LogDriverOrStr = Field(alias="logDriver")
    """The log driver to use for the container. For tasks on Fargate, the supported log drivers are awslogs, splunk, and
    awsfirelens. For tasks hosted on Amazon EC2 instances, the supported log drivers are awslogs, fluentd, gelf,
    json-file, journald, syslog, splunk, and awsfirelens. For tasks on Amazon ECS Managed Instances, the supported log
    drivers are awslogs, splunk, awsfirelens, and json-file. For more information about using the awslogs log driver,
    see Send Amazon ECS logs to CloudWatch in the Amazon Elastic Container Service Developer Guide. For more information
    about using the awsfirelens log"""

    options: Optional[dict[str, str]] = UNSET
    """The configuration options to send to the log driver. The options you can specify depend on the log driver. Some
    of the options you can specify when you use the awslogs log driver to route logs to Amazon CloudWatch include the
    following: awslogs-create-group Required: No Specify whether you want the log group to be created automatically. If
    this option isn't specified, it defaults to false. Your IAM policy must include the logs:CreateLogGroup permission
    before you attempt to use awslogs-create-group. awslogs-region Required: Yes Specify the Amazon Web Services Region
    that the awslogs log driver"""

    secret_options: Optional[list[Secret]] = Field(default=UNSET, alias="secretOptions")
    """The secrets to pass to the log configuration. For more information, see Specifying sensitive data in the Amazon
    Elastic Container Service Developer Guide."""


class LogConfigurationDict(TypedDict):
    log_driver: LogDriverOrStr
    options: NotRequired[dict[str, str]]
    secret_options: NotRequired[list[SecretDict]]
