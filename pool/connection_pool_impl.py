from typing import Optional
from threading import Lock

from .connection_pool import ConnectionPool
from .database_connection import DatabaseConnection


class ConnectionPoolImpl(ConnectionPool):

    _instance = None
    lock = Lock()

    def __new__(cls,max_connections):
        if cls._instance==None:
            with cls.lock:
                if cls._instance==None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self,max_connections):
        self.count = 0
        self.available = []
        for i in range(max_connections):
            self.count += 1
            self.available.append(DatabaseConnection())

    @staticmethod
    def get_instance(max_connections) -> ConnectionPool:
        return ConnectionPoolImpl(max_connections)

    @classmethod
    def reset_instance(cls) -> None:
        cls._instance = None

    def initialize_pool(self) -> None:
        pass

    def get_connection(self) -> Optional[DatabaseConnection]:
        if len(self.available)>0:
            return self.available.pop()
        self.count += 1
        return DatabaseConnection()

    def release_connection(self, connection: DatabaseConnection) -> None:
        self.available.append(connection)

    def get_available_connections_count(self) -> int:
        return len(self.available)

    def get_total_connections_count(self) -> int:
        return self.count
