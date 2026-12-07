from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.propagate_tags_ebs_tag_specification import PropagateTagsEbsTagSpecificationOrStr
from .tag_model import TagModel, TagModelDict


class EbsTagSpecification(SdkBaseModel):
    resource_type: Literal["volume"] = Field(default="volume", alias="resourceType")
    """The type of volume resource."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags applied to this Amazon EBS volume. AmazonECSCreated and AmazonECSManaged are reserved tags that can't be
    used."""

    propagate_tags: Optional[PropagateTagsEbsTagSpecificationOrStr] = Field(default=UNSET, alias="propagateTags")
    """Determines whether to propagate the tags from the task definition to the Amazon EBS volume. Tags can only
    propagate to a SERVICE specified in ServiceVolumeConfiguration. If no value is specified, the tags aren't
    propagated."""


class EbsTagSpecificationDict(TypedDict):
    resource_type: Literal["volume"]
    tags: NotRequired[list[TagModelDict]]
    propagate_tags: NotRequired[PropagateTagsEbsTagSpecificationOrStr]
