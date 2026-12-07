from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterTaskDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterTaskDefinitionError:
    def map(self, status_code: int, content: bytes) -> RegisterTaskDefinitionErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_task_definition_error_mapper: Final[
    ErrorMapper[RegisterTaskDefinitionErrorBody]
] = _RegisterTaskDefinitionError()
