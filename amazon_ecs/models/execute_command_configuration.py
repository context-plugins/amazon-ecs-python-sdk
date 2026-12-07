from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.logging import LoggingOrStr
from .execute_command_log_configuration import ExecuteCommandLogConfiguration, ExecuteCommandLogConfigurationDict


class ExecuteCommandConfiguration(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """Specify an Key Management Service key ID to encrypt the data between the local client and the container."""

    logging: Optional[LoggingOrStr] = UNSET
    """The log setting to use for redirecting logs for your execute command results. The following log settings are
    available. NONE: The execute command session is not logged. DEFAULT: The awslogs configuration in the task
    definition is used. If no logging parameter is specified, it defaults to this value. If no awslogs log driver is
    configured in the task definition, the output won't be logged. OVERRIDE: Specify the logging details as a part of
    logConfiguration. If the OVERRIDE logging option is specified, the logConfiguration is required."""

    log_configuration: Optional[ExecuteCommandLogConfiguration] = Field(default=UNSET, alias="logConfiguration")


class ExecuteCommandConfigurationDict(TypedDict):
    kms_key_id: NotRequired[str]
    logging: NotRequired[LoggingOrStr]
    log_configuration: NotRequired[ExecuteCommandLogConfigurationDict]
