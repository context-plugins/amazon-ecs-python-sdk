from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_amazon_ec2_container_service_clusters_api import IncludeAmazonEc2ContainerServiceClustersApiOrStr


class DescribeClustersRequest(SdkBaseModel):
    clusters: Optional[list[str]] = UNSET
    """A list of up to 100 cluster names or full cluster Amazon Resource Name (ARN) entries. If you do not specify a
    cluster, the default cluster is assumed."""

    include: Optional[list[IncludeAmazonEc2ContainerServiceClustersApiOrStr]] = UNSET
    """Determines whether to include additional information about the clusters in the response. If this field is
    omitted, this information isn't included. If ATTACHMENTS is specified, the attachments for the container instances
    or tasks within the cluster are included, for example the capacity providers. If SETTINGS is specified, the settings
    for the cluster are included. If CONFIGURATIONS is specified, the configuration for the cluster is included. If
    STATISTICS is specified, the task and service count is included, separated by launch type. If TAGS is specified, the
    metadata tags associated with the"""


class DescribeClustersRequestDict(TypedDict):
    clusters: NotRequired[list[str]]
    include: NotRequired[list[IncludeAmazonEc2ContainerServiceClustersApiOrStr]]
