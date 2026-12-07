from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAccountSetting(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING = "AmazonEC2ContainerServiceV20141113.PutAccountSetting"

    __str__ = str.__str__


XAmzTargetPutAccountSettingOrStr: TypeAlias = Annotated[
    XAmzTargetPutAccountSetting | str, open_enum_validator(XAmzTargetPutAccountSetting)
]
