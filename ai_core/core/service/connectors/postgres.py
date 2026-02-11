import psycopg2
from psycopg2 import sql



class PostgresConnector:
    def __init__(self,user: str, password: str, host: str, port: int, database: str):
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.database = database

    def get_connection(self):
        """
        Return a new psycopg2 connection using stored credentials.
        Caller is responsible for closing the connection.
        """
        return psycopg2.connect(
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
            database=self.database
        )

    def testConnection(self) -> bool:
        """
        Test connection to the PostgreSQL database.
        Returns True if connection is successful, False otherwise.
        """
        try:
            connection = psycopg2.connect(
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
            database=self.database
            )
            connection.close()
            return True
        except Exception as e:
            print(f"Error connecting to PostgreSQL server: {e}")
            return False
        
    def extractSchema(self) -> dict:
        """
        Extract the database schema.
        Returns a dictionary with table names as keys and list of columns as values.
        """
        schema = {}
        try:
            connection = psycopg2.connect(
                user=self.user,
                password=self.password,
                host=self.host,
                port=self.port,
                database=self.database
            )
            cursor = connection.cursor() 
            cursor.execute("""
                SELECT table_name, column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public'
                ORDER BY table_name, ordinal_position;
            """)
            rows = cursor.fetchall()
            for table_name, column_name, data_type in rows:
                if table_name not in schema:
                    schema[table_name] = []
                schema[table_name].append({'column_name': column_name, 'data_type': data_type})

        except Exception as e:
            print(f"Error extracting schema: {e}")
        finally:
            if connection:
                cursor.close()
                connection.close()
        return schema