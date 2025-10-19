"""
This module defines the configuration settings for the application.
"""
from pydantic_settings import BaseSettings
from pydantic import Field


class Config(BaseSettings):
    """
    Configuration settings for the application.
    """
    ENV: str = Field(default="development", env="ENV")
    SERVICE_NAME: str = Field(default="algorithm-visualizer-backend", env="SERVICE_NAME")
    APP_VERSION: str = Field(default="1.0.0", env="APP_VERSION")
    PORT: int = Field(default=8000, env="PORT")

    @property
    def DEBUG(self) -> bool:
        return self.ENV == "development"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

    def __repr__(self) -> str:
        return (
            ">> ENV:          {}\n".format(self.ENV) +
            ">> SERVICE_NAME: {}\n".format(self.SERVICE_NAME) +
            ">> APP_VERSION:  {}\n".format(self.APP_VERSION) +
            ">> PORT:         {}".format(self.PORT)
        )

config = Config()