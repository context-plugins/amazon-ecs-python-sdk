from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServiceError:
    def map(self, status_code: int, content: bytes) -> UpdateServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_error_mapper: Final[ErrorMapper[UpdateServiceErrorBody]] = _UpdateServiceError()
