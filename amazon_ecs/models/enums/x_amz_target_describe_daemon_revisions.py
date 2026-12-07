from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDaemonRevisions(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_REVISIONS = "AmazonEC2ContainerServiceV20141113.DescribeDaemonRevisions"

    __str__ = str.__str__


XAmzTargetDescribeDaemonRevisionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDaemonRevisions | str, open_enum_validator(XAmzTargetDescribeDaemonRevisions)
]
