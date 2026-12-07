from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_status import HealthStatusOrStr
from .managed_agent import ManagedAgent, ManagedAgentDict
from .network_binding import NetworkBinding, NetworkBindingDict
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .sharing_strategy import SharingStrategy, SharingStrategyDict


class Container(SdkBaseModel):
    container_arn: Optional[str] = Field(default=UNSET, alias="containerArn")
    """The Amazon Resource Name (ARN) of the container."""

    task_arn: Optional[str] = Field(default=UNSET, alias="taskArn")
    """The ARN of the task."""

    name: Optional[str] = UNSET
    """The name of the container."""

    image: Optional[str] = UNSET
    """The image used for the container."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The container image manifest digest."""

    runtime_id: Optional[str] = Field(default=UNSET, alias="runtimeId")
    """The ID of the Docker container."""

    last_status: Optional[str] = Field(default=UNSET, alias="lastStatus")
    """The last known status of the container."""

    exit_code: Optional[int] = Field(default=UNSET, alias="exitCode")
    """The exit code returned from the container."""

    reason: Optional[str] = UNSET
    """A short (1024 max characters) human-readable string to provide additional details about a running or stopped
    container."""

    network_bindings: Optional[list[NetworkBinding]] = Field(default=UNSET, alias="networkBindings")
    """The network bindings associated with the container."""

    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfaces")
    """The network interfaces associated with the container."""

    health_status: Optional[HealthStatusOrStr] = Field(default=UNSET, alias="healthStatus")
    """The health status of the container. If health checks aren't configured for this container in its task definition,
    then it reports the health status as UNKNOWN."""

    managed_agents: Optional[list[ManagedAgent]] = Field(default=UNSET, alias="managedAgents")
    """The details of any Amazon ECS managed agents associated with the container."""

    cpu: Optional[str] = UNSET
    """The number of CPU units set for the container. The value is 0 if no value was specified in the container
    definition when the task definition was registered."""

    memory: Optional[str] = UNSET
    """The hard limit (in MiB) of memory set for the container."""

    memory_reservation: Optional[str] = Field(default=UNSET, alias="memoryReservation")
    """The soft limit (in MiB) of memory set for the container."""

    gpu_ids: Optional[list[str]] = Field(default=UNSET, alias="gpuIds")
    """The IDs of each GPU assigned to the container."""

    neuron_device_ids: Optional[list[str]] = Field(default=UNSET, alias="neuronDeviceIds")
    """The IDs of each Neuron device assigned to the container."""

    gpu_sharing_strategy: Optional[SharingStrategy] = Field(default=UNSET, alias="gpuSharingStrategy")
    """Exactly one member is set."""


class ContainerDict(TypedDict):
    container_arn: NotRequired[str]
    task_arn: NotRequired[str]
    name: NotRequired[str]
    image: NotRequired[str]
    image_digest: NotRequired[str]
    runtime_id: NotRequired[str]
    last_status: NotRequired[str]
    exit_code: NotRequired[int]
    reason: NotRequired[str]
    network_bindings: NotRequired[list[NetworkBindingDict]]
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    health_status: NotRequired[HealthStatusOrStr]
    managed_agents: NotRequired[list[ManagedAgentDict]]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    memory_reservation: NotRequired[str]
    gpu_ids: NotRequired[list[str]]
    neuron_device_ids: NotRequired[list[str]]
    gpu_sharing_strategy: NotRequired[SharingStrategyDict]
