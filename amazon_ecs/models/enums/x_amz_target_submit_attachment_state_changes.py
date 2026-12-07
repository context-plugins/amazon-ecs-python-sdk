from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSubmitAttachmentStateChanges(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_ATTACHMENT_STATE_CHANGES = "AmazonEC2ContainerServiceV20141113.SubmitAttachmentStateChanges"

    __str__ = str.__str__


XAmzTargetSubmitAttachmentStateChangesOrStr: TypeAlias = Annotated[
    XAmzTargetSubmitAttachmentStateChanges | str, open_enum_validator(XAmzTargetSubmitAttachmentStateChanges)
]
