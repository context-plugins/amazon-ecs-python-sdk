from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterTaskDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterTaskDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeregisterTaskDefinitionErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_task_definition_error_mapper: Final[
    ErrorMapper[DeregisterTaskDefinitionErrorBody]
] = _DeregisterTaskDefinitionError()
