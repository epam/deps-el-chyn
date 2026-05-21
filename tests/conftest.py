import pytest

from deps_el_chyn import init_containers


@pytest.fixture
def containers():
    return init_containers()


@pytest.fixture
def config(containers):
    return containers.config


@pytest.fixture
def external_services(containers):
    return containers.external_services


@pytest.fixture
def document_proxy(external_services):
    return external_services.document_proxy


@pytest.fixture
def ner_proxy(external_services):
    return external_services.ner_proxy


@pytest.fixture
def omr_proxy(external_services):
    return external_services.omr_proxy


@pytest.fixture
def tables_proxy(external_services):
    return external_services.tables_proxy
