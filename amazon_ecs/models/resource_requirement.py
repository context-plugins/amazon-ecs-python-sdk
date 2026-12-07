from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_ec2_container_service_task_definitions_api import (
    TypeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .sharing_strategy import SharingStrategy, SharingStrategyDict


class ResourceRequirement(SdkBaseModel):
    value: Optional[str] = UNSET
    """The value for the specified resource type. You must specify this parameter unless the type is GPU and you specify
    sharingStrategy. When the type is GPU, the value is the number of physical GPUs the Amazon ECS container agent
    reserves for the container. The number of GPUs that's reserved for all containers in a task can't exceed the number
    of available GPUs on the container instance that the task is launched on. You can also specify ALL to allocate all
    available GPUs on the instance to the container. When the type is NeuronDevice, the value must be ALL. This
    allocates all available Neuron devic"""

    type_: TypeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr = Field(alias="type")
    """The type of resource to assign to a container."""

    sharing_strategy: Optional[SharingStrategy] = Field(default=UNSET, alias="sharingStrategy")
    """Exactly one member is set."""


class ResourceRequirementDict(TypedDict):
    value: NotRequired[str]
    type_: TypeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr
    sharing_strategy: NotRequired[SharingStrategyDict]
