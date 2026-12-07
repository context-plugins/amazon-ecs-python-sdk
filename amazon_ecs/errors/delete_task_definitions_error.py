from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTaskDefinitionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTaskDefinitionsError:
    def map(self, status_code: int, content: bytes) -> DeleteTaskDefinitionsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_task_definitions_error_mapper: Final[ErrorMapper[DeleteTaskDefinitionsErrorBody]] = _DeleteTaskDefinitionsError()
