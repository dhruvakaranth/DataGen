
from langchain_community.llms import ollama
from langgraph.graph import START, StateGraph
from langchain_openai import ChatOpenAI
from ai_core.core.service.common.state import State, SqlQueryOutput
from langchain_core.messages import SystemMessage
from langgraph.types import interrupt,Command
from ai_core.core.service.connectors.postgres import PostgresConnector
import re
from typing import Literal


class SqlAgent:
    def __init__(self,user: str, password: str, host: str, port: int, database: str):
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.database = database
        self.llm = ChatOpenAI(model_name="google/gemini-2.5-flash", temperature=0, base_url = "https://api.ai.public.rakuten-it.com/google-vertexai-us/oai-spec/v1/",api_key="raik-sk-3acb2b0fcr10ai38ba6001af864c595888cc5f8c8d434c38ba6001af864c5958")

    def generateSqlQuery(self, state:State) -> dict:
        """
        Generate SQL query based on the provided state using LLM.
        Returns a dictionary with the generated SQL query.
        """
        table_info = PostgresConnector(self.user, self.password, self.host, self.port, self.database).extractSchema()
        structured_llm = self.llm.with_structured_output(SqlQueryOutput)
        response = structured_llm.invoke([SystemMessage(content=f"""You are an expert SQL query generator. Generate an SQL query for the following request and table info {table_info}""")]+state["messages"])
        if hasattr(response, "query"):
            raw = response.query
        elif isinstance(response, dict) and "query" in response:
            raw = response["query"]
        else:
            raw = str(response)
        cleanQuery = re.sub(r'\s+', ' ', raw.replace('\\n', ' ').replace('\n', ' ')).strip()
        return {"query":cleanQuery}
    
    def approvalNode(self,state:State) -> Command[Literal["executeQuery","END"]]:
        """
        Approval node to decide whether to execute the query or end the process.
        Returns a Command indicating the next step.
        """
        decision = interrupt({
        "message": "Please review the SQL query before execution.",
        "query": state["query"]
            })
        if decision is True:
            return Command(goto="executeQuery")
        else:
            return Command(goto="END")

    def executeQuery(self,state:State) ->dict:
        """
        Execute the generated SQL query on the PostgreSQL database.
        Returns a dictionary with the query results.
        """
        query = state.get("query")
        if not query:
            return {"messages": "No query to execute"}
        try:
            connection = PostgresConnector(self.user, self.password, self.host, self.port, self.database)
            conn = connection.get_connection()
            cursor = conn.cursor()
            cursor.execute(query)
            qtype = query.strip().split()[0].lower() if query.strip() else ""
            if qtype == "select":
                results = cursor.fetchall()
            else:
                conn.commit()
                results = {"messages": cursor.rowcount}
            cursor.close()
            conn.close()
            return {"messages": results}
        except Exception as e:
            return {"error": str(e)}

    def buildGraph(self) -> StateGraph:
        """
        Build the state graph for SQL query generation.
        Returns a StateGraph object.
        """
        builder = StateGraph(State)
        builder.add_node("generateSqlQuery", self.generateSqlQuery)
        builder.add_node("executeQuery", self.executeQuery)
        builder.add_edge(START, "generateSqlQuery")
        builder.add_edge("generateSqlQuery", "executeQuery")
        graph = builder.compile()
        return graph
    

