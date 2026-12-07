from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServiceError:
    def map(self, status_code: int, content: bytes) -> DeleteServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_service_error_mapper: Final[ErrorMapper[DeleteServiceErrorBody]] = _DeleteServiceError()
