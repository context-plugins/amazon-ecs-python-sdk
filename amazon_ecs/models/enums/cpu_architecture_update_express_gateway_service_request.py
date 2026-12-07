from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuArchitectureUpdateExpressGatewayServiceRequest(str, Enum):
    """The CPU architecture that the task runs on. If you don't specify a value, the service keeps its current
    architecture. Valid values: X86_64 - The x86 64-bit architecture. ARM64 - The 64-bit ARM architecture. Changing the
    architecture starts a new deployment that replaces the running tasks. Ensure that the container image you specify
    supports the architecture you choose. The operating system family for an Express service is always LINUX. You can't
    specify cpuArchitecture together with taskDefinitionArn."""

    X86_64 = "X86_64"
    ARM64 = "ARM64"

    __str__ = str.__str__


CpuArchitectureUpdateExpressGatewayServiceRequestOrStr: TypeAlias = Annotated[
    CpuArchitectureUpdateExpressGatewayServiceRequest | str,
    open_enum_validator(CpuArchitectureUpdateExpressGatewayServiceRequest),
]
