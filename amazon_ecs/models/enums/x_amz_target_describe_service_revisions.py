from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeServiceRevisions(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_REVISIONS = "AmazonEC2ContainerServiceV20141113.DescribeServiceRevisions"

    __str__ = str.__str__


XAmzTargetDescribeServiceRevisionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeServiceRevisions | str, open_enum_validator(XAmzTargetDescribeServiceRevisions)
]
