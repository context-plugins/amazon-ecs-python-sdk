from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartTaskError:
    def map(self, status_code: int, content: bytes) -> StartTaskErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_task_error_mapper: Final[ErrorMapper[StartTaskErrorBody]] = _StartTaskError()
