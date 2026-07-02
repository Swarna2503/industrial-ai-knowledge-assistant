from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # Azure OpenAI
    azure_openai_endpoint: str = Field(..., env="AZURE_OPENAI_ENDPOINT")
    azure_openai_key: str = Field(..., env="AZURE_OPENAI_KEY")
    azure_openai_deployment: str = Field(..., env="AZURE_OPENAI_DEPLOYMENT")

    # Azure AI Search
    azure_search_endpoint: str = Field(..., env="AZURE_SEARCH_ENDPOINT")
    azure_search_key: str = Field(..., env="AZURE_SEARCH_KEY")
    azure_search_index: str = Field(..., env="AZURE_SEARCH_INDEX")

    # Snowflake
    snowflake_account: str = Field(..., env="SNOWFLAKE_ACCOUNT")
    snowflake_user: str = Field(..., env="SNOWFLAKE_USER")
    snowflake_password: str = Field(..., env="SNOWFLAKE_PASSWORD")
    snowflake_database: str = Field(..., env="SNOWFLAKE_DATABASE")
    snowflake_schema: str = Field(..., env="SNOWFLAKE_SCHEMA")

    # Neo4j
    neo4j_uri: str = Field(..., env="NEO4J_URI")
    neo4j_user: str = Field(..., env="NEO4J_USER")
    neo4j_password: str = Field(..., env="NEO4J_PASSWORD")

    # MCP Server
    mcp_server_url: str = Field(..., env="MCP_SERVER_URL")

    # General
    app_name: str = "Industrial AI Knowledge Assistant"
    environment: str = Field("local", env="APP_ENV")

    # Pydantic v2 settings config
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }


settings = Settings()
