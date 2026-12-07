from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagResource4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagResource4Error:
    def map(self, status_code: int, content: bytes) -> TagResource4ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_resource4_error_mapper: Final[ErrorMapper[TagResource4ErrorBody]] = _TagResource4Error()
