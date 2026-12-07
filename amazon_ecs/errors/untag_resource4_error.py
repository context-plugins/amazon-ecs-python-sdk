from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagResource4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagResource4Error:
    def map(self, status_code: int, content: bytes) -> UntagResource4ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_resource4_error_mapper: Final[ErrorMapper[UntagResource4ErrorBody]] = _UntagResource4Error()
