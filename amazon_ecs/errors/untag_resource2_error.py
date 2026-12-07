from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagResource2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagResource2Error:
    def map(self, status_code: int, content: bytes) -> UntagResource2ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_resource2_error_mapper: Final[ErrorMapper[UntagResource2ErrorBody]] = _UntagResource2Error()
