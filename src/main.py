from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from src.helpers.database import connect_db, disconnect_db
# from src.router.graph import schema
from src.graphql.create.Message import schema as create_message_schema

app = FastAPI()

# Initialize database on startup
@app.on_event("startup")
async def startup():
    connect_db()

@app.on_event("shutdown")
async def shutdown():
    disconnect_db()

# Add GraphQL endpoint
graphql_app = GraphQLRouter(create_message_schema)
app.include_router(graphql_app, prefix="/graphql")

@app.get('/')
async def read_root():
    return {"message": "Hello, World!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)