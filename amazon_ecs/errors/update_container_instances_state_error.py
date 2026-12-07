from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContainerInstancesStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContainerInstancesStateError:
    def map(self, status_code: int, content: bytes) -> UpdateContainerInstancesStateErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_container_instances_state_error_mapper: Final[
    ErrorMapper[UpdateContainerInstancesStateErrorBody]
] = _UpdateContainerInstancesStateError()
