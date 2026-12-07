from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGatewayRouteErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGatewayRouteError:
    def map(self, status_code: int, content: bytes) -> DescribeGatewayRouteErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_gateway_route_error_mapper: Final[ErrorMapper[DescribeGatewayRouteErrorBody]] = _DescribeGatewayRouteError()
