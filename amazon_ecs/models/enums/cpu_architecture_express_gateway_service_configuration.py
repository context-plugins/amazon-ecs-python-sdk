from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuArchitectureExpressGatewayServiceConfiguration(str, Enum):
    """The CPU architecture that the task runs on. Valid values: X86_64 - The x86 64-bit architecture. ARM64 - The
    64-bit ARM architecture. Different service revisions can report different architectures. This value isn't returned
    when the service uses a customer-provided task definition that doesn't specify a CPU architecture."""

    X86_64 = "X86_64"
    ARM64 = "ARM64"

    __str__ = str.__str__


CpuArchitectureExpressGatewayServiceConfigurationOrStr: TypeAlias = Annotated[
    CpuArchitectureExpressGatewayServiceConfiguration | str,
    open_enum_validator(CpuArchitectureExpressGatewayServiceConfiguration),
]
