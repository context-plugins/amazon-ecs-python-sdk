from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .setting_amazon_ec2_container_service_operations_api import (
    SettingAmazonEc2ContainerServiceOperationsApi,
    SettingAmazonEc2ContainerServiceOperationsApiDict,
)


class PutAccountSettingDefaultResponse(SdkBaseModel):
    setting: Optional[SettingAmazonEc2ContainerServiceOperationsApi] = UNSET


class PutAccountSettingDefaultResponseDict(TypedDict):
    setting: NotRequired[SettingAmazonEc2ContainerServiceOperationsApiDict]
