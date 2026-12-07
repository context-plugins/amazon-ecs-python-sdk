from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDaemons(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMONS = "AmazonEC2ContainerServiceV20141113.ListDaemons"

    __str__ = str.__str__


XAmzTargetListDaemonsOrStr: TypeAlias = Annotated[
    XAmzTargetListDaemons | str, open_enum_validator(XAmzTargetListDaemons)
]
