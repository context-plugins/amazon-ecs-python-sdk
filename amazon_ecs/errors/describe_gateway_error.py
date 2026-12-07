from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGatewayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGatewayError:
    def map(self, status_code: int, content: bytes) -> DescribeGatewayErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_gateway_error_mapper: Final[ErrorMapper[DescribeGatewayErrorBody]] = _DescribeGatewayError()
