from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attestation_policy_status import AttestationPolicyStatusOrStr
from .enums.isolation_mode_amazon_ec2_container_service_tasks_api import (
    IsolationModeAmazonEc2ContainerServiceTasksApiOrStr,
)


class TrustedExecutionSummary(SdkBaseModel):
    isolation_mode: IsolationModeAmazonEc2ContainerServiceTasksApiOrStr = Field(alias="isolationMode")
    """The isolation mode that the task runs in. This value mirrors the isolationMode that was set in the task
    definition's TrustedExecutionConfiguration. SHARED: The task shares the underlying Amazon EC2 instance with other
    tasks. This is the default isolation mode. ISOLATED_SANDBOX: The task runs in its own Nitro Sandbox, which is a
    lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is
    isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's
    memory or storage. For more information, see Is"""

    attestation_policy_status: Optional[AttestationPolicyStatusOrStr] = Field(
        default=UNSET, alias="attestationPolicyStatus"
    )
    """The status of the attestation policy for the task. This value is present only for tasks that use the
    CONFIDENTIAL_SANDBOX isolation mode."""


class TrustedExecutionSummaryDict(TypedDict):
    isolation_mode: IsolationModeAmazonEc2ContainerServiceTasksApiOrStr
    attestation_policy_status: NotRequired[AttestationPolicyStatusOrStr]
