from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .daemon_container_definition import DaemonContainerDefinition, DaemonContainerDefinitionDict
from .daemon_volume import DaemonVolume, DaemonVolumeDict
from .enums.ipc_mode import IpcModeOrStr
from .enums.pid_mode import PidModeOrStr
from .enums.status_amazon_ec2_container_service_daemon_task_definition_api import (
    StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
)


class DaemonTaskDefinition(SdkBaseModel):
    daemon_task_definition_arn: Optional[str] = Field(default=UNSET, alias="daemonTaskDefinitionArn")
    """The full Amazon Resource Name (ARN) of the daemon task definition."""

    family: Optional[str] = UNSET
    """The name of a family that this daemon task definition is registered to."""

    revision: Optional[int] = UNSET
    """The revision of the daemon task in a particular family. The revision is a version number of a daemon task
    definition in a family. When you register a daemon task definition for the first time, the revision is 1. Each time
    that you register a new revision of a daemon task definition in the same family, the revision value always increases
    by one."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The short name or full Amazon Resource Name (ARN) of the IAM role that grants containers in the daemon task
    permission to call Amazon Web Services APIs on your behalf."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission
    to make Amazon Web Services API calls on your behalf."""

    container_definitions: Optional[list[DaemonContainerDefinition]] = Field(
        default=UNSET, alias="containerDefinitions"
    )
    """A list of container definitions in JSON format that describe the containers that make up the daemon task."""

    volumes: Optional[list[DaemonVolume]] = UNSET
    """The list of data volume definitions for the daemon task."""

    cpu: Optional[str] = UNSET
    """The number of CPU units used by the daemon task."""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) used by the daemon task."""

    status: Optional[StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr] = UNSET
    """The status of the daemon task definition. The valid values are ACTIVE, DELETE_IN_PROGRESS, and DELETED."""

    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The Unix timestamp for the time when the daemon task definition was registered."""

    delete_requested_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteRequestedAt")
    """The Unix timestamp for the time when the daemon task definition delete was requested."""

    registered_by: Optional[str] = Field(default=UNSET, alias="registeredBy")
    """The principal that registered the daemon task definition."""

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


class DaemonTaskDefinitionDict(TypedDict):
    daemon_task_definition_arn: NotRequired[str]
    family: NotRequired[str]
    revision: NotRequired[int]
    task_role_arn: NotRequired[str]
    execution_role_arn: NotRequired[str]
    container_definitions: NotRequired[list[DaemonContainerDefinitionDict]]
    volumes: NotRequired[list[DaemonVolumeDict]]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr]
    registered_at: NotRequired[RFC3339DateTime]
    delete_requested_at: NotRequired[RFC3339DateTime]
    registered_by: NotRequired[str]
    pid_mode: NotRequired[PidModeOrStr]
    ipc_mode: NotRequired[IpcModeOrStr]
