import httpx
import strawberry
from typing import Optional
from fastapi import APIRouter

router = APIRouter()

SWAPI_GRAPHQL_URL = "https://swapi-graphql.netlify.app/graphql"

@strawberry.type
class Character:
    name: str
    gender: Optional[str] = None
    birthYear: Optional[str] = None

@strawberry.type
class Query:
    @strawberry.field
    async def getCharacter(self, id: str) -> Optional[Character]:
        """Fetch a character from SWAPI GraphQL API"""
        query = """
        query {
            person(id: "%s") {
                name
                gender
                birthYear
            }
        }
        """ % id
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    SWAPI_GRAPHQL_URL,
                    json={"query": query},
                    timeout=10.0
                )
                response.raise_for_status()
                
                # Handle empty response
                if not response.text:
                    return None
                
                data = response.json()
                
                if "errors" in data:
                    print(f"API Errors: {data['errors']}")
                    return None
                
                person = data.get("data", {}).get("person")
                if person:
                    return Character(
                        name=person.get("name"),
                        gender=person.get("gender"),
                        birthYear=person.get("birthYear")
                    )
                return None
        except Exception as e:
            print(f"Error fetching character: {e}")
            return None

schema = strawberry.Schema(query=Query)
