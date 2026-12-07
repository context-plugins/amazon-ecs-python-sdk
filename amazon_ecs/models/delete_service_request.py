from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteServiceRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service to delete. If you do not
    specify a cluster, the default cluster is assumed."""

    service: str
    """The name of the service to delete."""

    force: Optional[bool] = UNSET
    """If true, allows you to delete a service even if it wasn't scaled down to zero tasks. It's only necessary to use
    this if the service uses the REPLICA scheduling strategy."""


class DeleteServiceRequestDict(TypedDict):
    cluster: NotRequired[str]
    service: str
    force: NotRequired[bool]
