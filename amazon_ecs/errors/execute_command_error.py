from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteCommandErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteCommandError:
    def map(self, status_code: int, content: bytes) -> ExecuteCommandErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_command_error_mapper: Final[ErrorMapper[ExecuteCommandErrorBody]] = _ExecuteCommandError()
