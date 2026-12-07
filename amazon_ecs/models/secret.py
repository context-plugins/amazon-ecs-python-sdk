from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Secret(SdkBaseModel):
    name: str
    """The name of the secret."""

    value_from: str = Field(alias="valueFrom")
    """The secret to expose to the container. The supported values are either the full ARN of the Secrets Manager secret
    or the full ARN of the parameter in the SSM Parameter Store. For information about the require Identity and Access
    Management permissions, see Required IAM permissions for Amazon ECS secrets (for Secrets Manager) or Required IAM
    permissions for Amazon ECS secrets (for Systems Manager Parameter store) in the Amazon Elastic Container Service
    Developer Guide. If the SSM Parameter Store parameter exists in the same Region as the task you're launching, then
    you can use either the full A"""


class SecretDict(TypedDict):
    name: str
    value_from: str
