from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAttributesError:
    def map(self, status_code: int, content: bytes) -> ListAttributesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_attributes_error_mapper: Final[ErrorMapper[ListAttributesErrorBody]] = _ListAttributesError()
