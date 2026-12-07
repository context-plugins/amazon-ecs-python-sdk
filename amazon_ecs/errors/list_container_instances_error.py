from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContainerInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContainerInstancesError:
    def map(self, status_code: int, content: bytes) -> ListContainerInstancesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_container_instances_error_mapper: Final[
    ErrorMapper[ListContainerInstancesErrorBody]
] = _ListContainerInstancesError()
