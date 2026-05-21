import pytest


@pytest.fixture
def document_url():
    return "http://localhost:8000"


@pytest.fixture
def api_key():
    return "589b6914-ec33-41c5-9baf-7032ee9cf5d1"


@pytest.fixture
def set_document_url(config, document_url):
    with config.document_url.override(document_url):
        yield


@pytest.fixture
def set_api_key(config, api_key):
    with config.api_key.override(api_key):
        yield


@pytest.fixture
def set_ner_url(config, document_url):
    with config.ner_url.override("http://localhost:8000/api/ner/v1"):
        yield


@pytest.fixture
def set_omr_url(config, document_url):
    with config.omr_url.override("http://localhost:8000/api/omr"):
        yield


@pytest.fixture
def set_tables_url(config, document_url):
    with config.tables_url.override("http://localhost:8000/api/tables/v1"):
        yield
