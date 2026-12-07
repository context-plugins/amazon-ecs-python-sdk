from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTaskDefinitionFamilies2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTaskDefinitionFamilies2Error:
    def map(self, status_code: int, content: bytes) -> ListTaskDefinitionFamilies2ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_task_definition_families2_error_mapper: Final[
    ErrorMapper[ListTaskDefinitionFamilies2ErrorBody]
] = _ListTaskDefinitionFamilies2Error()
