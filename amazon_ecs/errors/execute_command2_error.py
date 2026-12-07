from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteCommand2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteCommand2Error:
    def map(self, status_code: int, content: bytes) -> ExecuteCommand2ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_command2_error_mapper: Final[ErrorMapper[ExecuteCommand2ErrorBody]] = _ExecuteCommand2Error()
