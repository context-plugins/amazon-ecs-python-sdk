from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServiceRevisionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServiceRevisionsError:
    def map(self, status_code: int, content: bytes) -> DescribeServiceRevisionsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_service_revisions_error_mapper: Final[
    ErrorMapper[DescribeServiceRevisionsErrorBody]
] = _DescribeServiceRevisionsError()
