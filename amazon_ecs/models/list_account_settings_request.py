from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_list_account_settings_request import NameListAccountSettingsRequestOrStr


class ListAccountSettingsRequest(SdkBaseModel):
    name: Optional[NameListAccountSettingsRequestOrStr] = UNSET
    """The name of the account setting you want to list the settings for."""

    value: Optional[str] = UNSET
    """The value of the account settings to filter results with. You must also specify an account setting name to use
    this parameter."""

    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The ARN of the principal, which can be a user, role, or the root user. If this field is omitted, the account
    settings are listed only for the authenticated user. In order to use this parameter, you must be the root user, or
    the principal. Federated users assume the account setting of the root user and can't have explicit account settings
    set for them."""

    effective_settings: Optional[bool] = Field(default=UNSET, alias="effectiveSettings")
    """Determines whether to return the effective settings. If true, the account settings for the root user or the
    default setting for the principalArn are returned. If false, the account settings for the principalArn are returned
    if they're set. Otherwise, no account settings are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListAccountSettings request indicating that more results are available to
    fulfill the request and further calls will be needed. If maxResults was provided, it's possible the number of
    results to be fewer than maxResults. This token should be treated as an opaque identifier that is only used to
    retrieve the next items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of account setting results returned by ListAccountSettings in paginated output. When this
    parameter is used, ListAccountSettings only returns maxResults results in a single page along with a nextToken
    response element. The remaining results of the initial request can be seen by sending another ListAccountSettings
    request with the returned nextToken value. This value can be between 1 and 10. If this parameter isn't used, then
    ListAccountSettings returns up to 10 results and a nextToken value if applicable."""


class ListAccountSettingsRequestDict(TypedDict):
    name: NotRequired[NameListAccountSettingsRequestOrStr]
    value: NotRequired[str]
    principal_arn: NotRequired[str]
    effective_settings: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
