from typing import Any

from deps_asb import ASBSettings
from deps_kafka import KafkaSettings
from deps_message_flow import MessagingDriverEnum
from deps_rabbitmq import RabbitMQTLSSettings
from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from deps_el_chyn.extras.settings import ServiceInfoSettings


class Settings(BaseSettings):
    model_config = SettingsConfigDict(case_sensitive=False, use_enum_values=True)

    env: str = "development"
    verify_ssl: bool = True
    api_key: str | None = None
    info: ServiceInfoSettings = ServiceInfoSettings()
    logger_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")

    messaging_driver: MessagingDriverEnum
    messaging_driver_settings: Any = Field(
        default=None, validation_alias="MESSAGING_DRIVER_SETTINGS"
    )
    message_broker_connection_string: str

    document_type_url: str
    file_storage_type: str | None = None
    file_storage_url: str
    unifier_url: str
    extraction_url: str
    ocr_url: str
    document_url: str
    ner_url: str
    omr_url: str
    tables_url: str
    parsing_url: str

    unified_table_row_chunk_size: int = 1000
    unified_table_column_chunk_size: int = 100
    extracted_table_row_chunk_size: int = 100

    instrumentation_enabled: bool = False

    @model_validator(mode="after")
    def validate_token_if_auth_is_enabled(self):
        if getattr(self, "auth_enabled", None) and not (
            getattr(self, "access_token", None) or self.api_key
        ):
            raise ValueError(
                "Please provide ACCESS_TOKEN or API_KEY when auth is enabled"
            )
        return self

    @field_validator("messaging_driver_settings", mode="before")
    @classmethod
    def validate_messaging_driver_settings(cls, v, info):  # noqa: N805
        messaging_driver = info.data.get("messaging_driver")
        if not messaging_driver:
            raise ValueError("Invalid messaging driver")

        if messaging_driver == MessagingDriverEnum.ASB.value:
            return ASBSettings()
        elif messaging_driver == MessagingDriverEnum.KAFKA.value:
            return KafkaSettings()
        elif messaging_driver == MessagingDriverEnum.RABBITMQ.value:
            return RabbitMQTLSSettings().dict()  # TODO: use BaseSettings

        raise ValueError(f"Driver {messaging_driver} is not implemented")
