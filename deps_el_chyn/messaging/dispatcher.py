import logging

from dependency_injector.wiring import Provide, inject
from deps_message_flow.commands.consumer import (
    CommandDispatcher,
    CommandHandlersBuilder,
)
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer

from deps_el_chyn.containers import Containers
from deps_el_chyn.domain.events import ExtractDocument
from deps_el_chyn.domain.interfaces import IDocumentExtractor

from .handlers import extract_document_handler

logger = logging.getLogger(__name__)


__all__ = ["run_message_dispatcher"]


@inject
def make_message_dispatcher(
    command_channel: str,
    command_queue: str,
    consumer: IMessageConsumer = Provide[Containers.messaging.consumer],
    producer: IMessageProducer = Provide[Containers.messaging.producer],
) -> IMessageConsumer:
    logger.info("Start consuming...")

    commands_handlers = (
        CommandHandlersBuilder.from_channel(command_channel)
        .on_message(ExtractDocument, extract_document_handler)
        .for_queue(command_queue)
        .build()
    )

    cd = CommandDispatcher(commands_handlers, consumer, producer)
    cd.initialize()

    return consumer


def register_command_queue(channel_name: str) -> str:
    return f"{channel_name.lower()}-extraction-queue"


@inject
def run_message_dispatcher(
    document_extractor: IDocumentExtractor, containers: Containers = Provide[Containers]
) -> None:
    containers.document_extractor.provided_by(document_extractor)

    command_channel = containers.application().get_command_channel(
        document_extractor.plugin,
    )
    command_queue = register_command_queue(command_channel)
    consumer = make_message_dispatcher(
        command_channel=command_channel, command_queue=command_queue
    )

    consumer.start_consuming()  # type: ignore
