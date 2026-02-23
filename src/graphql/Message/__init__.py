import strawberry

from src.graphql.Message.create import Mutation
from src.graphql.Message.read import Query

schema = strawberry.Schema(mutation=Mutation, query=Query)