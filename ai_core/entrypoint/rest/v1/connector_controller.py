from fastapi import APIRouter
from ai_core.core.service.connectors.postgres import PostgresConnector
from ai_core.utils.api_responses import APISuccessResponse, APIErrorResponse
from ai_core.core.service.chatbot_service import ChatbotService
connectorRouter: APIRouter = APIRouter()


@connectorRouter.get("/postgresConnect")
async def postgres_connect(user= str,
            password=str,
            host=str,
            port=int,
            database=str):
    """
    Test connection to a PostgreSQL database.
    """
    connector = PostgresConnector(user, password, host, port, database)
    connection_status = connector.testConnection()
    if connection_status:
        return APISuccessResponse(message = "Connection successful", status = 200, data={"status": "Connection successful"})
    else:
        return APIErrorResponse(message = "Connection failed", status = 500, data={"status": "Connection failed"})
    

@connectorRouter.post("/postgresSchema")
async def postgres_schema(user=str,
            password=str,
            host=str,
            port=int,
            database=str):
    """
    Retrieve the schema of a PostgreSQL database.
    """
    connector = PostgresConnector(user, password, host, port, database)
    schema = connector.extractSchema()
    return APISuccessResponse(message="Schema retrieved successfully", status=200, data={"schema": schema})

@connectorRouter.post("/sqlQuery")
def sql_query(user=str,
            password=str,
            host=str,
            port=int,
            database=str,query=str):
    """
    Generate SQL query based on user input.
    """
    ChatbotService_instance = ChatbotService(user, password, host, port, database)
    answer, generated_query = ChatbotService_instance.onUserMessage(message = query)
    return APISuccessResponse(message="SQL query generated successfully", status=200, data={"query": generated_query, "answer": answer})