from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .setting import Setting, SettingDict


class DeleteAccountSettingResponse(SdkBaseModel):
    setting: Optional[Setting] = UNSET


class DeleteAccountSettingResponseDict(TypedDict):
    setting: NotRequired[SettingDict]
