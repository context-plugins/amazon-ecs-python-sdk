from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterDaemonTaskDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterDaemonTaskDefinitionError:
    def map(self, status_code: int, content: bytes) -> RegisterDaemonTaskDefinitionErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_daemon_task_definition_error_mapper: Final[
    ErrorMapper[RegisterDaemonTaskDefinitionErrorBody]
] = _RegisterDaemonTaskDefinitionError()
