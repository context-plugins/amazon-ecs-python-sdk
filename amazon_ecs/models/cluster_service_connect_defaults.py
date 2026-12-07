from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterServiceConnectDefaults(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace. When you create a service and
    don't specify a Service Connect configuration, this namespace is used."""


class ClusterServiceConnectDefaultsDict(TypedDict):
    namespace: NotRequired[str]
