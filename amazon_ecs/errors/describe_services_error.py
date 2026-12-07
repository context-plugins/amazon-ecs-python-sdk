from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServicesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServicesError:
    def map(self, status_code: int, content: bytes) -> DescribeServicesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_services_error_mapper: Final[ErrorMapper[DescribeServicesErrorBody]] = _DescribeServicesError()
