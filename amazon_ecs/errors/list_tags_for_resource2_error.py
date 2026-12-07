from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResource2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResource2Error:
    def map(self, status_code: int, content: bytes) -> ListTagsForResource2ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource2_error_mapper: Final[ErrorMapper[ListTagsForResource2ErrorBody]] = _ListTagsForResource2Error()
