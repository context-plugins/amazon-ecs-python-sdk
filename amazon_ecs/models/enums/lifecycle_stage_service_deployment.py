from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStageServiceDeployment(str, Enum):
    """The current lifecycle stage of the deployment. Possible values include: RECONCILE_SERVICE The reconciliation
    stage that only happens when you start a new service deployment with more than 1 service revision in an ACTIVE
    state. PRE_SCALE_UP The green service revision has not started. The blue service revision is handling 100% of the
    production traffic. There is no test traffic. SCALE_UP The stage when the green service revision scales up to 100%
    and launches new tasks. The green service revision is not serving any traffic at this point. POST_SCALE_UP The green
    service revision has started. The"""

    RECONCILE_SERVICE = "RECONCILE_SERVICE"
    PRE_SCALE_UP = "PRE_SCALE_UP"
    SCALE_UP = "SCALE_UP"
    POST_SCALE_UP = "POST_SCALE_UP"
    TEST_TRAFFIC_SHIFT = "TEST_TRAFFIC_SHIFT"
    POST_TEST_TRAFFIC_SHIFT = "POST_TEST_TRAFFIC_SHIFT"
    PRODUCTION_TRAFFIC_SHIFT = "PRODUCTION_TRAFFIC_SHIFT"
    POST_PRODUCTION_TRAFFIC_SHIFT = "POST_PRODUCTION_TRAFFIC_SHIFT"
    BAKE_TIME = "BAKE_TIME"
    CLEAN_UP = "CLEAN_UP"

    __str__ = str.__str__


LifecycleStageServiceDeploymentOrStr: TypeAlias = Annotated[
    LifecycleStageServiceDeployment | str, open_enum_validator(LifecycleStageServiceDeployment)
]
