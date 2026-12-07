from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateServiceError:
    def map(self, status_code: int, content: bytes) -> CreateServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_service_error_mapper: Final[ErrorMapper[CreateServiceErrorBody]] = _CreateServiceError()
