from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResource3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResource3Error:
    def map(self, status_code: int, content: bytes) -> ListTagsForResource3ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource3_error_mapper: Final[ErrorMapper[ListTagsForResource3ErrorBody]] = _ListTagsForResource3Error()
