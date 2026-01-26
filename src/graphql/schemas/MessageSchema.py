import strawberry
import datetime

@strawberry.type
class Message:
    question: str
    answer: str
    cid: str
    conv_id: str
    timestamp: datetime.datetime