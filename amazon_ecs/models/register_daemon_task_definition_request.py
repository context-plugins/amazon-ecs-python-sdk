from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_container_definition import DaemonContainerDefinition, DaemonContainerDefinitionDict
from .daemon_volume import DaemonVolume, DaemonVolumeDict
from .enums.ipc_mode import IpcModeOrStr
from .enums.pid_mode import PidModeOrStr
from .tag_model import TagModel, TagModelDict


class RegisterDaemonTaskDefinitionRequest(SdkBaseModel):
    family: str
    """You must specify a family for a daemon task definition. This family is used as a name for your daemon task
    definition. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The short name or full Amazon Resource Name (ARN) of the IAM role that containers in this daemon task can assume.
    All containers in this daemon task are granted the permissions that are specified in this role."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission
    to make Amazon Web Services API calls on your behalf. The task execution role is required for daemon tasks that pull
    container images from Amazon ECR or send container logs to CloudWatch."""

    container_definitions: list[DaemonContainerDefinition] = Field(alias="containerDefinitions")
    """A list of container definitions in JSON format that describe the containers that make up your daemon task."""

    cpu: Optional[str] = UNSET
    """The number of CPU units used by the daemon task. It can be expressed as an integer using CPU units (for example,
    1024)."""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) used by the daemon task. It can be expressed as an integer using MiB (for example,
    1024)."""

    volumes: Optional[list[DaemonVolume]] = UNSET
    """A list of volume definitions in JSON format that containers in your daemon task can use."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the daemon task definition to help you categorize and organize them. Each tag
    consists of a key and an optional value. You define both of them. The following basic restrictions apply to tags:
    Maximum number of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have
    only one value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters
    in UTF-8 If your tagging schema is used across multiple services and resources, remember that other services may
    have restrictions on allowed chara"""

    pid_mode: Optional[PidModeOrStr] = Field(default=UNSET, alias="pidMode")
    """The PID namespace mode for the daemon. The valid values are none and shared. The default is none. If none is
    specified or no value is provided, the daemon runs with its own PID namespace, isolated from other tasks. If shared
    is specified, the daemon joins the host PID namespace, making it accessible to non-daemon tasks that use pidMode:
    "host" or other daemons that use pidMode: "shared"."""

    ipc_mode: Optional[IpcModeOrStr] = Field(default=UNSET, alias="ipcMode")
    """The IPC namespace mode for the daemon. The valid values are none and shared. The default is none. If none is
    specified or no value is provided, the daemon runs with its own IPC namespace, isolated from other tasks. If shared
    is specified, the daemon joins the host IPC namespace, making it accessible to non-daemon tasks that use ipcMode:
    "host" or other daemons that use ipcMode: "shared"."""


class RegisterDaemonTaskDefinitionRequestDict(TypedDict):
    family: str
    task_role_arn: NotRequired[str]
    execution_role_arn: NotRequired[str]
    container_definitions: list[DaemonContainerDefinitionDict]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    volumes: NotRequired[list[DaemonVolumeDict]]
    tags: NotRequired[list[TagModelDict]]
    pid_mode: NotRequired[PidModeOrStr]
    ipc_mode: NotRequired[IpcModeOrStr]
