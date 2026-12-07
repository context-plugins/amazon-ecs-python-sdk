from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_file import EnvironmentFile, EnvironmentFileDict
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .resource_requirement import ResourceRequirement, ResourceRequirementDict


class ContainerOverride(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the container that receives the override. This parameter is required if any override is specified."""

    command: Optional[list[str]] = UNSET
    """The command to send to the container that overrides the default command from the Docker image or the task
    definition. You must also specify a container name."""

    environment: Optional[list[KeyValuePair]] = UNSET
    """The environment variables to send to the container. You can add new environment variables, which are added to the
    container at launch, or you can override the existing environment variables from the Docker image or the task
    definition. You must also specify a container name."""

    environment_files: Optional[list[EnvironmentFile]] = Field(default=UNSET, alias="environmentFiles")
    """A list of files containing the environment variables to pass to a container, instead of the value from the
    container definition."""

    cpu: Optional[int] = UNSET
    """The number of cpu units reserved for the container, instead of the default value from the task definition. You
    must also specify a container name."""

    memory: Optional[int] = UNSET
    """The hard limit (in MiB) of memory to present to the container, instead of the default value from the task
    definition. If your container attempts to exceed the memory specified here, the container is killed. You must also
    specify a container name."""

    memory_reservation: Optional[int] = Field(default=UNSET, alias="memoryReservation")
    """The soft limit (in MiB) of memory to reserve for the container, instead of the default value from the task
    definition. You must also specify a container name."""

    resource_requirements: Optional[list[ResourceRequirement]] = Field(default=UNSET, alias="resourceRequirements")
    """The type and amount of a resource to assign to a container, instead of the default value from the task
    definition. The supported resources are GPUs and Neuron devices."""


class ContainerOverrideDict(TypedDict):
    name: NotRequired[str]
    command: NotRequired[list[str]]
    environment: NotRequired[list[KeyValuePairDict]]
    environment_files: NotRequired[list[EnvironmentFileDict]]
    cpu: NotRequired[int]
    memory: NotRequired[int]
    memory_reservation: NotRequired[int]
    resource_requirements: NotRequired[list[ResourceRequirementDict]]
