from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolationMode(str, Enum):
    """The isolation mode for tasks that use this task definition. The isolation mode determines how a task is isolated
    from other tasks on the same Amazon EC2 instance. SHARED: The task shares the underlying Amazon EC2 instance with
    other tasks. This is the default isolation mode. ISOLATED_SANDBOX: The task runs in its own Nitro Sandbox, which is
    a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is
    isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's
    memory or storage. For more info"""

    SHARED = "SHARED"
    ISOLATED_SANDBOX = "ISOLATED_SANDBOX"
    CONFIDENTIAL_SANDBOX = "CONFIDENTIAL_SANDBOX"

    __str__ = str.__str__


IsolationModeOrStr: TypeAlias = Annotated[IsolationMode | str, open_enum_validator(IsolationMode)]
