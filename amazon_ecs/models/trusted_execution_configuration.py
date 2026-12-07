from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.isolation_mode import IsolationModeOrStr


class TrustedExecutionConfiguration(SdkBaseModel):
    isolation_mode: IsolationModeOrStr = Field(alias="isolationMode")
    """The isolation mode for tasks that use this task definition. The isolation mode determines how a task is isolated
    from other tasks on the same Amazon EC2 instance. SHARED: The task shares the underlying Amazon EC2 instance with
    other tasks. This is the default isolation mode. ISOLATED_SANDBOX: The task runs in its own Nitro Sandbox, which is
    a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is
    isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's
    memory or storage. For more info"""

    attestation_policy: Optional[str] = Field(default=UNSET, alias="attestationPolicy")
    """The base64-encoded attestation policy envelope for the task. The policy specifies which containers are allowed to
    run and the runtime configuration that is cryptographically attested. This parameter is required when isolationMode
    is CONFIDENTIAL_SANDBOX."""


class TrustedExecutionConfigurationDict(TypedDict):
    isolation_mode: IsolationModeOrStr
    attestation_policy: NotRequired[str]
