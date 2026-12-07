from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.include_query_parameters import IncludeQueryParametersOrStr


class ServiceConnectAccessLogConfiguration(SdkBaseModel):
    format: FormatOrStr
    """The format for Service Connect access log output. Choose TEXT for human-readable logs or JSON for structured data
    that integrates well with log analysis tools."""

    include_query_parameters: Optional[IncludeQueryParametersOrStr] = Field(
        default=UNSET, alias="includeQueryParameters"
    )
    """Specifies whether to include query parameters in Service Connect access logs. When enabled, query parameters from
    HTTP requests are included in the access logs. Consider security and privacy implications when enabling this
    feature, as query parameters may contain sensitive information such as request IDs and tokens. By default, this
    parameter is DISABLED."""


class ServiceConnectAccessLogConfigurationDict(TypedDict):
    format: FormatOrStr
    include_query_parameters: NotRequired[IncludeQueryParametersOrStr]
