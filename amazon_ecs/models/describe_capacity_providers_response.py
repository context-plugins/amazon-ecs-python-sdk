from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider import CapacityProvider, CapacityProviderDict
from .failure_model import FailureModel, FailureModelDict


class DescribeCapacityProvidersResponse(SdkBaseModel):
    capacity_providers: Optional[list[CapacityProvider]] = Field(default=UNSET, alias="capacityProviders")
    """The list of capacity providers."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeCapacityProviders request. When the results of a
    DescribeCapacityProviders request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class DescribeCapacityProvidersResponseDict(TypedDict):
    capacity_providers: NotRequired[list[CapacityProviderDict]]
    failures: NotRequired[list[FailureModelDict]]
    next_token: NotRequired[str]
