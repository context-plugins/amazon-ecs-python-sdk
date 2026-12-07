from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The CPU architecture. You can run your Linux tasks on an ARM-based platform by setting the value to ARM64. This
    option is available for tasks that run on Linux Amazon EC2 instance, Amazon ECS Managed Instances, or Linux
    containers on Fargate."""

    X86_64 = "X86_64"
    ARM64 = "ARM64"

    __str__ = str.__str__


CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(CpuArchitectureAmazonEc2ContainerServiceTaskDefinitionsApi),
]
