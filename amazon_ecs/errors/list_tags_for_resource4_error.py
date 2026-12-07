from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResource4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResource4Error:
    def map(self, status_code: int, content: bytes) -> ListTagsForResource4ErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource4_error_mapper: Final[ErrorMapper[ListTagsForResource4ErrorBody]] = _ListTagsForResource4Error()
