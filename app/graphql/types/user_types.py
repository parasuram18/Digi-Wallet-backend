import strawberry


@strawberry.type
class HealthCheck:
    status : str