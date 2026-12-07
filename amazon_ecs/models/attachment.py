from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_value_pair import KeyValuePair, KeyValuePairDict


class Attachment(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the attachment."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the attachment, such as ElasticNetworkInterface, Service Connect, and AmazonElasticBlockStorage."""

    status: Optional[str] = UNSET
    """The status of the attachment. Valid values are PRECREATED, CREATED, ATTACHING, ATTACHED, DETACHING, DETACHED,
    DELETED, and FAILED."""

    details: Optional[list[KeyValuePair]] = UNSET
    """Details of the attachment. For elastic network interfaces, this includes the network interface ID, the MAC
    address, the subnet ID, and the private IPv4 address. For Service Connect services, this includes portName,
    clientAliases, discoveryName, and ingressPortOverride. For Elastic Block Storage, this includes roleArn,
    deleteOnTermination, volumeName, volumeId, and statusReason (only when the attachment fails to create or attach)."""


class AttachmentDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    status: NotRequired[str]
    details: NotRequired[list[KeyValuePairDict]]
