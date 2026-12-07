from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAccountSettingDefault(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING_DEFAULT = "AmazonEC2ContainerServiceV20141113.PutAccountSettingDefault"

    __str__ = str.__str__


XAmzTargetPutAccountSettingDefaultOrStr: TypeAlias = Annotated[
    XAmzTargetPutAccountSettingDefault | str, open_enum_validator(XAmzTargetPutAccountSettingDefault)
]
