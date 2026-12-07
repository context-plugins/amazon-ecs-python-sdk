from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDaemonTaskDefinitionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDaemonTaskDefinitionsError:
    def map(self, status_code: int, content: bytes) -> ListDaemonTaskDefinitionsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_daemon_task_definitions_error_mapper: Final[
    ErrorMapper[ListDaemonTaskDefinitionsErrorBody]
] = _ListDaemonTaskDefinitionsError()
