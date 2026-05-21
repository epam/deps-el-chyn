import logging

from dependency_injector.wiring import Provide, inject
from deps_message_flow.commands.common import (
    CommandMessageHeaders,
    make_message_for_command,
)
from deps_message_flow.commands.consumer import (
    CommandHandlerReplyBuilder,
    CommandMessage,
)
from deps_message_flow.events.mappers import JsonMapper
from deps_message_flow.messaging.common import IMessage
from deps_message_flow.messaging.producer import IMessageProducer

from deps_el_chyn.application import Application
from deps_el_chyn.containers import Containers
from deps_el_chyn.domain.events import PerformExtractionStepReply
from deps_el_chyn.domain.exceptions import BusinessException

from .error_type import ErrorType

__all__ = ["extract_document_handler"]

logger = logging.getLogger(__name__)

REPLY_TO_MOCK = "NONE"


@inject
def extract_document_handler(
    command_message: CommandMessage,
    application_service: Application = Provide[Containers.application],
    command_producer: IMessageProducer = Provide[Containers.messaging.producer],
) -> list[IMessage]:
    error_type = None
    error_message = None
    try:
        application_service.extract_document(
            document_id=int(command_message.command.document_id),
            language=command_message.command.language,
            engine=command_message.command.engine,
        )

    except BusinessException as e:
        error_type, error_message = ErrorType.BUSINESS, str(e)
    except Exception as e:
        error_type, error_message = ErrorType.SYSTEM, str(e)
    if error_type is not None:
        logger.error(
            f"Failed to extract document with id {command_message.command.document_id}! \n Reason: {error_message}"
        )

    command_reply = PerformExtractionStepReply(
        error_type=error_type, error_message=error_message
    )
    message_reply = make_message_for_command(
        channel=command_message.message.headers[CommandMessageHeaders.REPLY_TO],
        payload=JsonMapper().serialize(command_reply),
        command_type=command_reply.__class__.__name__,
        reply_to=REPLY_TO_MOCK,
    )

    return [CommandHandlerReplyBuilder.with_success(message_reply)]
