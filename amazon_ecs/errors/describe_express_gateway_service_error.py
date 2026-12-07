from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeExpressGatewayServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeExpressGatewayServiceError:
    def map(self, status_code: int, content: bytes) -> DescribeExpressGatewayServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_express_gateway_service_error_mapper: Final[
    ErrorMapper[DescribeExpressGatewayServiceErrorBody]
] = _DescribeExpressGatewayServiceError()
