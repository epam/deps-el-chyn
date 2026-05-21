import logging

from deps_el_chyn.entrypoint import init_containers
from deps_el_chyn.settings import Settings

logging.basicConfig(
    level=Settings().logger_level.upper(),
    format="[%(asctime)s] [%(name)s: %(levelname)s] %(message)s",  # noqa: WPS323
    datefmt="%Y-%m-%d %I:%M:%S",  # noqa: WPS323
)

containers = init_containers()

unifier_proxy = containers.external_services.unifier_proxy
file_storage_proxy = containers.external_services.file_storage_proxy
ocr_proxy = containers.external_services.ocr_proxy
document_proxy = containers.external_services.document_proxy
omr_proxy = containers.external_services.omr_proxy
ner_proxy = containers.external_services.ner_proxy
tables_proxy = containers.external_services.tables_proxy
parsing_proxy = containers.external_services.parsing_proxy
