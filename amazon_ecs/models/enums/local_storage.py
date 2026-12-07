from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocalStorage(str, Enum):
    """Indicates whether to include instance types with local storage. Set to included to allow local storage, excluded
    to exclude it, or required to use only instances with local storage."""

    INCLUDED = "included"
    REQUIRED = "required"
    EXCLUDED = "excluded"

    __str__ = str.__str__


LocalStorageOrStr: TypeAlias = Annotated[LocalStorage | str, open_enum_validator(LocalStorage)]
