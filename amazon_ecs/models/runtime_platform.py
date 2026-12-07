from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cpu_architecture_amazon_ec2_container_service_task_definitions_api import (
    CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.operating_system_family import OperatingSystemFamilyOrStr


class RuntimePlatform(SdkBaseModel):
    cpu_architecture: Optional[CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApiOrStr] = Field(
        default=UNSET, alias="cpuArchitecture"
    )
    """The CPU architecture. You can run your Linux tasks on an ARM-based platform by setting the value to ARM64. This
    option is available for tasks that run on Linux Amazon EC2 instance, Amazon ECS Managed Instances, or Linux
    containers on Fargate."""

    operating_system_family: Optional[OperatingSystemFamilyOrStr] = Field(default=UNSET, alias="operatingSystemFamily")
    """The operating system."""


class RuntimePlatformDict(TypedDict):
    cpu_architecture: NotRequired[CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    operating_system_family: NotRequired[OperatingSystemFamilyOrStr]
