from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTaskDefinitionFamiliesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTaskDefinitionFamiliesError:
    def map(self, status_code: int, content: bytes) -> ListTaskDefinitionFamiliesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_task_definition_families_error_mapper: Final[
    ErrorMapper[ListTaskDefinitionFamiliesErrorBody]
] = _ListTaskDefinitionFamiliesError()
