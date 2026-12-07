from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTaskDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTaskDefinitionError:
    def map(self, status_code: int, content: bytes) -> DescribeTaskDefinitionErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_task_definition_error_mapper: Final[
    ErrorMapper[DescribeTaskDefinitionErrorBody]
] = _DescribeTaskDefinitionError()
