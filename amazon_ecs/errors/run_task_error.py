from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RunTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RunTaskError:
    def map(self, status_code: int, content: bytes) -> RunTaskErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


run_task_error_mapper: Final[ErrorMapper[RunTaskErrorBody]] = _RunTaskError()
