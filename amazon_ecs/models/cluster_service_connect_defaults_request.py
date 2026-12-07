from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusterServiceConnectDefaultsRequest(SdkBaseModel):
    namespace: str
    """The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace that's used when you create a
    service and don't specify a Service Connect configuration. The namespace name can include up to 1024 characters. The
    name is case-sensitive. The name can't include greater than (&gt;), less than (&lt;), double quotation marks ("), or
    slash (/). If you enter an existing namespace name or ARN, then that namespace will be used. Any namespace type is
    supported. The namespace must be in this account and this Amazon Web Services Region. If you enter a new name, a
    Cloud Map namespace will be"""


class ClusterServiceConnectDefaultsRequestDict(TypedDict):
    namespace: str
