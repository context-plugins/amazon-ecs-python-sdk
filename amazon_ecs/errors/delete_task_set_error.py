from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTaskSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTaskSetError:
    def map(self, status_code: int, content: bytes) -> DeleteTaskSetErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_task_set_error_mapper: Final[ErrorMapper[DeleteTaskSetErrorBody]] = _DeleteTaskSetError()
