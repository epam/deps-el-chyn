from typing import Any, Dict, Optional, Type, Union

from dependency_injector import containers, providers, resources
from deps_asb import ASBClient, ASBConsumer, ASBProducer
from deps_kafka import KafkaClient, KafkaConsumer, KafkaProducer
from deps_message_flow import MessagingDriverEnum
from deps_message_flow.events.publisher import DomainEventPublisher
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer
from deps_rabbitmq import RabbitMQClient, RabbitMQConsumer, RabbitMQProducer

from deps_el_chyn.application import Application
from deps_el_chyn.domain.interfaces import IDocumentExtractor
from deps_el_chyn.infrastructure.services import ExtractionService
from deps_el_chyn.infrastructure.services.proxies import (
    DocumentProxy,
    ExtractionProxy,
    FileStorageProxy,
    NERProxy,
    OCRProxy,
    OMRProxy,
    ParsingProxy,
    TablesProxy,
    UnifierProxy,
)

MessagingClient = Union[ASBClient, KafkaClient, RabbitMQClient]


class MessageBrokerResource(resources.Resource):
    def init(  # type: ignore
        self,
        driver_type: str,
        expected_driver: str,
        client: Type[MessagingClient],
        message_connection_string: str,
        **kwargs: Dict[str, Any],
    ) -> Optional[MessagingClient]:
        return (
            client(message_connection_string, **kwargs)
            if driver_type == expected_driver
            else None
        )

    def shutdown(self, resource: Optional[MessagingClient]) -> None:  # type: ignore
        if resource:
            resource.close()


class MessageBrokers(containers.DeclarativeContainer):
    config = providers.Configuration()
    messaging_driver_settings = providers.Dependency(instance_of=object)

    broker_client: providers.Provider[MessagingClient] = providers.Selector(
        config.messaging_driver,
        asb=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.ASB.value,
            expected_driver=config.messaging_driver,
            client=ASBClient,
            message_connection_string=config.message_broker_connection_string,
            asb_settings=messaging_driver_settings,
        ),
        kafka=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.KAFKA.value,
            expected_driver=config.messaging_driver,
            client=KafkaClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
        rabbitmq=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.RABBITMQ.value,
            expected_driver=config.messaging_driver,
            client=RabbitMQClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
    )


class Messaging(containers.DeclarativeContainer):
    config = providers.Configuration()
    message_brokers = providers.DependenciesContainer()

    producer: providers.Provider[IMessageProducer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBProducer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
        ),
        kafka=providers.Singleton(
            KafkaProducer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQProducer,
            client=message_brokers.broker_client,
        ),
    )
    consumer: providers.Provider[IMessageConsumer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBConsumer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
            custom_subscription_name=config.messaging_driver_settings.subscription_name,
        ),
        kafka=providers.Singleton(
            KafkaConsumer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQConsumer,
            client=message_brokers.broker_client,
        ),
    )


class ExternalServices(containers.DeclarativeContainer):
    config = providers.Configuration()

    file_storage_proxy: providers.Provider[FileStorageProxy] = providers.Singleton(
        FileStorageProxy,
        storage=config.file_storage_type,
        base_url=config.file_storage_url,
        api_key=config.api_key,
    )

    unifier_proxy: providers.Provider[UnifierProxy] = providers.Singleton(
        UnifierProxy,
        base_url=config.unifier_url,
        api_key=config.api_key,
        table_row_chunk_size=config.unified_table_row_chunk_size,
        table_column_chunk_size=config.unified_table_column_chunk_size,
    )

    ocr_proxy: providers.Provider[OCRProxy] = providers.Singleton(
        OCRProxy,
        base_url=config.ocr_url,
        api_key=config.api_key,
    )

    extraction_proxy: providers.Provider[ExtractionProxy] = providers.Singleton(
        ExtractionProxy,
        base_url=config.extraction_url,
        api_key=config.api_key,
    )

    document_proxy: providers.Provider[DocumentProxy] = providers.Singleton(
        DocumentProxy,
        base_url=config.document_url,
        api_key=config.api_key,
    )

    ner_proxy: providers.Provider[NERProxy] = providers.Singleton(
        NERProxy,
        base_url=config.ner_url,
        api_key=config.api_key,
    )

    omr_proxy: providers.Provider[OMRProxy] = providers.Singleton(
        OMRProxy,
        base_url=config.omr_url,
        api_key=config.api_key,
    )

    tables_proxy: providers.Provider[TablesProxy] = providers.Singleton(
        TablesProxy,
        base_url=config.tables_url,
        api_key=config.api_key,
    )

    parsing_proxy: providers.Provider[ParsingProxy] = providers.Singleton(
        ParsingProxy,
        base_url=config.parsing_url,
        api_key=config.api_key,
    )


class Containers(containers.DeclarativeContainer):
    config = providers.Configuration()
    messaging_driver_settings = providers.Dependency(instance_of=object)

    document_extractor: providers.Provider[IDocumentExtractor] = providers.Dependency()

    external_services: providers.Container[ExternalServices] = providers.Container(
        ExternalServices, config=config
    )

    message_brokers: providers.Container[MessageBrokers] = providers.Container(
        MessageBrokers,
        config=config,
        messaging_driver_settings=messaging_driver_settings,
    )

    messaging: providers.Container[Messaging] = providers.Container(
        Messaging, config=config, message_brokers=message_brokers
    )
    domain_event_publisher: providers.Singleton[
        DomainEventPublisher
    ] = providers.Singleton(
        DomainEventPublisher,
        messaging.producer,
    )
    extraction_service: providers.Provider[ExtractionService] = providers.Singleton(
        ExtractionService,
        extraction_proxy=external_services.extraction_proxy,
        document_extractor=document_extractor,
        domain_event_publisher=domain_event_publisher,
        rows_per_table_chunk=config.extracted_table_row_chunk_size,
    )

    application: providers.Singleton[Application] = providers.Singleton(
        Application,
        extraction_proxy=external_services.extraction_proxy,
        extraction_service=extraction_service,
    )
