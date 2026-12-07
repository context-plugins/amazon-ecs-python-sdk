from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .setting import Setting, SettingDict


class ListAccountSettingsResponse(SdkBaseModel):
    settings: Optional[list[Setting]] = UNSET
    """The account settings for the resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListAccountSettings request. When the results of a ListAccountSettings
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListAccountSettingsResponseDict(TypedDict):
    settings: NotRequired[list[SettingDict]]
    next_token: NotRequired[str]
