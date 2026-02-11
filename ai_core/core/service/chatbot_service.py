
from ai_core.core.service.agents.sql_agent import SqlAgent





class ChatbotService:
    def __init__(self,user: str, password: str, host: str, port: int, database: str):
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.database = database
    
    def onUserMessage(self,message:str) -> dict:
        """
        Handle user message and generate SQL query.
        Returns a dictionary with the generated SQL query.
        """
        sql_agent = SqlAgent(self.user, self.password, self.host, self.port, self.database)
        graph = sql_agent.buildGraph()
        result = graph.invoke({"messages":message})
        print("Result from graph invocation:", result)
        answer = result.get("messages")
        query = result.get("query")

        return answer, query