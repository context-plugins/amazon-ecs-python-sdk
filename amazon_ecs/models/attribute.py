from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_type_amazon_ec2_container_service_attribute_api import (
    TargetTypeAmazonEc2ContainerServiceAttributeApiOrStr,
)


class Attribute(SdkBaseModel):
    name: str
    r"""The name of the attribute. The name must contain between 1 and 128 characters. The name may contain letters
    (uppercase and lowercase), numbers, hyphens (-), underscores (_), forward slashes (/), back slashes (\), or periods
    (.)."""

    value: Optional[str] = UNSET
    r"""The value of the attribute. The value must contain between 1 and 128 characters. It can contain letters
    (uppercase and lowercase), numbers, hyphens (-), underscores (_), periods (.), at signs (@), forward slashes (/),
    back slashes (\), colons (:), or spaces. The value can't start or end with a space."""

    target_type: Optional[TargetTypeAmazonEc2ContainerServiceAttributeApiOrStr] = Field(
        default=UNSET, alias="targetType"
    )
    """The type of the target to attach the attribute with. This parameter is required if you use the short form ID for
    a resource instead of the full ARN."""

    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The ID of the target. You can specify the short form ID for a resource or the full Amazon Resource Name (ARN)."""


class AttributeDict(TypedDict):
    name: str
    value: NotRequired[str]
    target_type: NotRequired[TargetTypeAmazonEc2ContainerServiceAttributeApiOrStr]
    target_id: NotRequired[str]
