from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServicePrimaryTaskSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServicePrimaryTaskSetError:
    def map(self, status_code: int, content: bytes) -> UpdateServicePrimaryTaskSetErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_primary_task_set_error_mapper: Final[
    ErrorMapper[UpdateServicePrimaryTaskSetErrorBody]
] = _UpdateServicePrimaryTaskSetError()
