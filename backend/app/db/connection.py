from neo4j import Driver, GraphDatabase

from app.config import settings


class Database:
    def __init__(self) -> None:
        self.driver: Driver = GraphDatabase.driver(
            settings.cognodb_uri,
            auth=(
                settings.cognodb_username,
                settings.cognodb_password,
            ),
        )

    def verify_connection(self) -> bool:
        try:
            self.driver.verify_connectivity()
            return True
        except Exception:
            return False

    def close(self) -> None:
        self.driver.close()


db = Database()