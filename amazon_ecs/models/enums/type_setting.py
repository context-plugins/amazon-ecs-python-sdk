from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSetting(str, Enum):
    """Indicates whether Amazon Web Services manages the account setting, or if the user manages it. aws_managed account
    settings are read-only, as Amazon Web Services manages such on the customer's behalf. Currently, the
    guardDutyActivate account setting is the only one Amazon Web Services manages."""

    USER = "user"
    AWS_MANAGED = "aws_managed"

    __str__ = str.__str__


TypeSettingOrStr: TypeAlias = Annotated[TypeSetting | str, open_enum_validator(TypeSetting)]
