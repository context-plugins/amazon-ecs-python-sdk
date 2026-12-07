from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Session(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The ID of the execute command session."""

    stream_url: Optional[str] = Field(default=UNSET, alias="streamUrl")
    """A URL to the managed agent on the container that the SSM Session Manager client uses to send commands and receive
    output from the container."""

    token_value: Optional[str] = Field(default=UNSET, alias="tokenValue")
    """An encrypted token value containing session and caller information. It's used to authenticate the connection to
    the container."""


class SessionDict(TypedDict):
    session_id: NotRequired[str]
    stream_url: NotRequired[str]
    token_value: NotRequired[str]
