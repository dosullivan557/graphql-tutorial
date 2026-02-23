import strawberry

from src.graphql.schemas.MessageSchema import Message
from src.helpers.database import get_db

@strawberry.type
class Query: 
    @strawberry.field
    def get_by_conv_id(self, conv_id: str) -> list[Message]:
        db = get_db()
        messages = db.messages.find({"conv_id": conv_id}).sort("timestamp", 1)
        return [Message(
            question=msg["question"],
            answer=msg["answer"],
            cid=msg["cid"],
            conv_id=msg["conv_id"],
            timestamp=msg["timestamp"]
        ) for msg in messages]

schema = strawberry.Schema(query=Query)