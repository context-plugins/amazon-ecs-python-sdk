from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_override import ContainerOverride, ContainerOverrideDict
from .ephemeral_storage import EphemeralStorage, EphemeralStorageDict
from .inference_accelerator_override import InferenceAcceleratorOverride, InferenceAcceleratorOverrideDict


class TaskOverride(SdkBaseModel):
    container_overrides: Optional[list[ContainerOverride]] = Field(default=UNSET, alias="containerOverrides")
    """One or more container overrides that are sent to a task."""

    cpu: Optional[str] = UNSET
    """The CPU override for the task."""

    inference_accelerator_overrides: Optional[list[InferenceAcceleratorOverride]] = Field(
        default=UNSET, alias="inferenceAcceleratorOverrides"
    )
    """The Elastic Inference accelerator override for the task."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role override for the task. For more information, see Amazon
    ECS task execution IAM role in the Amazon Elastic Container Service Developer Guide."""

    memory: Optional[str] = UNSET
    """The memory override for the task."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The Amazon Resource Name (ARN) of the role that containers in this task can assume. All containers in this task
    are granted the permissions that are specified in this role. For more information, see IAM Role for Tasks in the
    Amazon Elastic Container Service Developer Guide."""

    ephemeral_storage: Optional[EphemeralStorage] = Field(default=UNSET, alias="ephemeralStorage")


class TaskOverrideDict(TypedDict):
    container_overrides: NotRequired[list[ContainerOverrideDict]]
    cpu: NotRequired[str]
    inference_accelerator_overrides: NotRequired[list[InferenceAcceleratorOverrideDict]]
    execution_role_arn: NotRequired[str]
    memory: NotRequired[str]
    task_role_arn: NotRequired[str]
    ephemeral_storage: NotRequired[EphemeralStorageDict]
