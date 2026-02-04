from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from app.graphql.schema import schema

app = FastAPI(title= "Backend API")

graphql_router = GraphQLRouter(schema=schema)

app.include_router(router=graphql_router, prefix='/api')

@app.get('/')
def HealthCheck():
    return {'status':'server running successfully'}