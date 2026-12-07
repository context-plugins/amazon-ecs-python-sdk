from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagResource3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagResource3Error:
    def map(self, status_code: int, content: bytes) -> UntagResource3ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_resource3_error_mapper: Final[ErrorMapper[UntagResource3ErrorBody]] = _UntagResource3Error()
