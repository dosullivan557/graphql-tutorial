import strawberry
from datetime import datetime
from uuid import uuid4
from typing import Optional
from src.graphql.schemas.MessageSchema import Message
from src.helpers.database import get_db

@strawberry.type
class CreateMessagePayload:
    message: Message

@strawberry.type
class Query:
    @strawberry.field
    def hello(self) -> str:
        return "Hello"

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_message(
        self,
        question: str,
        answer: str,
        conv_id: Optional[str] = None,
        cid: Optional[str] = None,
    ) -> CreateMessagePayload:
        db = get_db()

        # Generate IDs server-side if not provided
        conv_id = conv_id or str(uuid4())
        cid = cid or str(uuid4())

        timestamp = datetime.utcnow()
        message_data = {
            "conv_id": conv_id,
            "cid": cid,
            "question": question,
            "answer": answer,
            "timestamp": timestamp,
        }

        # Insert into MongoDB
        db.messages.insert_one(message_data)

        # Create response object
        new_message = Message(
            question=question,
            answer=answer,
            cid=cid,
            conv_id=conv_id,
            timestamp=timestamp,
        )
        return CreateMessagePayload(message=new_message)

schema = strawberry.Schema(query=Query, mutation=Mutation)