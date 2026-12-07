from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolationModeAmazonEc2ContainerServiceTasksApi(str, Enum):
    """The isolation mode that the task runs in. This value mirrors the isolationMode that was set in the task
    definition's TrustedExecutionConfiguration. SHARED: The task shares the underlying Amazon EC2 instance with other
    tasks. This is the default isolation mode. ISOLATED_SANDBOX: The task runs in its own Nitro Sandbox, which is a
    lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is
    isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's
    memory or storage. For more information, see Is"""

    SHARED = "SHARED"
    ISOLATED_SANDBOX = "ISOLATED_SANDBOX"
    CONFIDENTIAL_SANDBOX = "CONFIDENTIAL_SANDBOX"

    __str__ = str.__str__


IsolationModeAmazonEc2ContainerServiceTasksApiOrStr: TypeAlias = Annotated[
    IsolationModeAmazonEc2ContainerServiceTasksApi | str,
    open_enum_validator(IsolationModeAmazonEc2ContainerServiceTasksApi),
]
