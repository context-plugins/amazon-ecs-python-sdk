from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContainerAgentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContainerAgentError:
    def map(self, status_code: int, content: bytes) -> UpdateContainerAgentErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_container_agent_error_mapper: Final[ErrorMapper[UpdateContainerAgentErrorBody]] = _UpdateContainerAgentError()
