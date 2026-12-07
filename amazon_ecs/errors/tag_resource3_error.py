from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagResource3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagResource3Error:
    def map(self, status_code: int, content: bytes) -> TagResource3ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_resource3_error_mapper: Final[ErrorMapper[TagResource3ErrorBody]] = _TagResource3Error()
