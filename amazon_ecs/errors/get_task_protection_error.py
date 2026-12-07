from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTaskProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTaskProtectionError:
    def map(self, status_code: int, content: bytes) -> GetTaskProtectionErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_task_protection_error_mapper: Final[ErrorMapper[GetTaskProtectionErrorBody]] = _GetTaskProtectionError()
