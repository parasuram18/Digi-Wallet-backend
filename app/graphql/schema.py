import strawberry

from app.graphql.queries.user_queries import UserQueries

schema = strawberry.Schema(query=UserQueries)