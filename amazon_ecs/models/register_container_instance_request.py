from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .platform_device import PlatformDevice, PlatformDeviceDict
from .resource import Resource, ResourceDict
from .tag_model import TagModel, TagModelDict
from .version_info import VersionInfo, VersionInfoDict


class RegisterContainerInstanceRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster to register your container instance with. If you
    do not specify a cluster, the default cluster is assumed."""

    instance_identity_document: Optional[str] = Field(default=UNSET, alias="instanceIdentityDocument")
    """The instance identity document for the EC2 instance to register. This document can be found by running the
    following command from the instance: curl http://169.254.169.254/latest/dynamic/instance-identity/document/"""

    instance_identity_document_signature: Optional[str] = Field(
        default=UNSET, alias="instanceIdentityDocumentSignature"
    )
    """The instance identity document signature for the EC2 instance to register. This signature can be found by running
    the following command from the instance: curl http://169.254.169.254/latest/dynamic/instance-identity/signature/"""

    total_resources: Optional[list[Resource]] = Field(default=UNSET, alias="totalResources")
    """The resources available on the instance."""

    version_info: Optional[VersionInfo] = Field(default=UNSET, alias="versionInfo")
    container_instance_arn: Optional[str] = Field(default=UNSET, alias="containerInstanceArn")
    """The ARN of the container instance (if it was previously registered)."""

    attributes: Optional[list[Attribute]] = UNSET
    """The container instance attributes that this container instance supports."""

    platform_devices: Optional[list[PlatformDevice]] = Field(default=UNSET, alias="platformDevices")
    """The devices that are available on the container instance. The supported device types are GPUs and Neuron
    devices."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the container instance to help you categorize and organize them. Each tag consists
    of a key and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of
    tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value.
    Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your
    tagging schema is used across multiple services and resources, remember that other services may have restrictions on
    allowed characters. Gener"""


class RegisterContainerInstanceRequestDict(TypedDict):
    cluster: NotRequired[str]
    instance_identity_document: NotRequired[str]
    instance_identity_document_signature: NotRequired[str]
    total_resources: NotRequired[list[ResourceDict]]
    version_info: NotRequired[VersionInfoDict]
    container_instance_arn: NotRequired[str]
    attributes: NotRequired[list[AttributeDict]]
    platform_devices: NotRequired[list[PlatformDeviceDict]]
    tags: NotRequired[list[TagModelDict]]
