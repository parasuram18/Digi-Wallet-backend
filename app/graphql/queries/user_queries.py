import strawberry
from ..types.user_types import *

@strawberry.type
class UserQueries:

    @strawberry.field
    async def healthcheck(self, server:str) -> HealthCheck:
        return HealthCheck(status=f'{server} server running success')