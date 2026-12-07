from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .daemon_container_image import DaemonContainerImage, DaemonContainerImageDict
from .enums.propagate_tags_amazon_ec2_container_service_operations_api import (
    PropagateTagsAmazonEc2ContainerServiceOperationsApiOrStr,
)


class DaemonRevision(SdkBaseModel):
    daemon_revision_arn: Optional[str] = Field(default=UNSET, alias="daemonRevisionArn")
    """The Amazon Resource Name (ARN) of the daemon revision."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that hosts the daemon."""

    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon for this revision."""

    daemon_task_definition_arn: Optional[str] = Field(default=UNSET, alias="daemonTaskDefinitionArn")
    """The Amazon Resource Name (ARN) of the daemon task definition used by this revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the daemon revision was created."""

    container_images: Optional[list[DaemonContainerImage]] = Field(default=UNSET, alias="containerImages")
    """The container images used by the daemon revision."""

    propagate_tags: Optional[PropagateTagsAmazonEc2ContainerServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """Specifies whether tags are propagated from the daemon to the daemon tasks."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Specifies whether Amazon ECS managed tags are turned on for the daemon tasks."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Specifies whether the execute command functionality is turned on for the daemon tasks."""

    critical: Optional[bool] = UNSET
    """If the critical parameter of this daemon revision is true, and the daemon task fails, stops, or becomes
    unhealthy, Amazon ECS drains the container instance and stops the other tasks running on it. If the parameter is
    false, the daemon task failure doesn't affect the other tasks on the instance, and doesn't block instance
    registration. The default value is true."""


class DaemonRevisionDict(TypedDict):
    daemon_revision_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    daemon_arn: NotRequired[str]
    daemon_task_definition_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    container_images: NotRequired[list[DaemonContainerImageDict]]
    propagate_tags: NotRequired[PropagateTagsAmazonEc2ContainerServiceOperationsApiOrStr]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    critical: NotRequired[bool]
