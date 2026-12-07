from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAttributesError:
    def map(self, status_code: int, content: bytes) -> DeleteAttributesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_attributes_error_mapper: Final[ErrorMapper[DeleteAttributesErrorBody]] = _DeleteAttributesError()
