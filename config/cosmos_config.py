import os
import urllib3
from azure.cosmos import CosmosClient, PartitionKey, exceptions
from dotenv import load_dotenv

# Disable SSL warnings for emulator
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Load environment variables
load_dotenv()


class CosmosConfig:
    """Cosmos DB configuration helper.

    Reads Cosmos DB settings from environment variables and manages
    the Cosmos SDK client, database and container objects.
    """

    def __init__(self):
        # Endpoint is not secret; default to localhost for local dev.
        self.endpoint = os.getenv('COSMOS_ENDPOINT', 'http://localhost:8081')

        # Credentials must come from the environment / .env file.
        # Never hardcode secrets in source code.
        self.key = os.getenv('COSMOS_KEY')

        self.database_name = os.getenv('COSMOS_DATABASE_NAME', 'vibenames_db')
        self.container_name = os.getenv('COSMOS_CONTAINER_NAME', 'names')

        self.client = None
        self.database = None
        self.container = None

    def initialize(self):
        """Initialize Cosmos DB client and create database/container.

        Returns True on success, False on failure.
        """
        if not self.key:
            print(
                "COSMOS_KEY not found. Set COSMOS_KEY in the environment "
                "or in the .env file. Never hardcode credentials."
            )
            return False

        try:
            print("Initializing Cosmos DB connection...")
            self.client = CosmosClient(
                self.endpoint,
                self.key,
                connection_verify=False
            )

            print("Creating database if not exists...")
            self.database = self.client.create_database_if_not_exists(
                id=self.database_name
            )

            print("Creating container if not exists...")
            self.container = self.database.create_container_if_not_exists(
                id=self.container_name,
                partition_key=PartitionKey(path="/id"),
                offer_throughput=400
            )

            print(
                "Successfully connected to Cosmos DB:",
                f"{self.database_name}/{self.container_name}"
            )
            return True

        except exceptions.CosmosHttpResponseError as e:
            print(f"Failed to connect to Cosmos DB: {e}")
            status = getattr(e, "status_code", None)
            if status is not None:
                print(f"Status code: {status}")
            return False

        except Exception as e:
            print(f"Unexpected error initializing Cosmos DB: {e}")
            return False

    def get_container(self):
        """Get the container instance, initializing if required."""
        if not self.container:
            if not self.initialize():
                raise Exception(
                    "Failed to initialize Cosmos DB. "
                    "Check environment variables and the .env file."
                )
        return self.container

    def get_client(self):
        """Get the client instance, initializing if required."""
        if not self.client:
            if not self.initialize():
                raise Exception(
                    "Failed to initialize Cosmos DB. "
                    "Check environment variables and the .env file."
                )
        return self.client


# Global instance
cosmos_config = CosmosConfig()
