from http import HTTPStatus

import json
import pytest
import requests_mock as request_mock

from deps_el_chyn.infrastructure.services.proxies.constants import ContentDispositions
from tests.unit.data.response_data import NER_RESPONSE, OMR_RESPONSE, TABLES_RESPONSE


@pytest.fixture
def file_name():
    return "10_14_2021 - invoice13.png"


@pytest.fixture
def file_content():
    return b"some_file_content"


@pytest.fixture
def document_id():
    return "133"


@pytest.fixture
def ocr_data():
    return [
    {
        "id": 1,
        "wordBoxes": [
            {
                "content": "OMB",
                "bbox": {
                    "x": 0.8470588235294118,
                    "y": 0.040606060606060604,
                    "w": 0.03215686274509804,
                    "h": 0.008181818181818182
                    },
                "confidence": 0.9295389556884766
                }
            ]
        }
    ]


@pytest.fixture
def source_id():
    return "64880c59a8604099b376c4f469c1cf59"


@pytest.fixture
def area():
    return {"y": 0,"x": 0,"w": 1,"h": 1}


@pytest.fixture
def blob_file():
    return "d475fe12cad44f45addb287ac1c8cb5a/preview/0.png"


@pytest.fixture
def find_document_original_file_success_request_mock(requests_mock, document_id, file_content):
    requests_mock.register_uri(
        "GET",
        f"http://localhost:8000/api/document/v1/documents/{document_id}/files",
        headers={"content-disposition": f'{ContentDispositions.INLINE}; filename="10_14_2021%20-%20invoice13.png"'},
        content=file_content,
    )

    yield requests_mock


@pytest.fixture
def find_document_original_file_success_request_mock_with_attachment_content_disposition(
    requests_mock, document_id, file_content,
):
    requests_mock.register_uri(
        "GET",
        f"http://localhost:8000/api/document/v1/documents/{document_id}/files",
        headers={
            "content-disposition": f'{ContentDispositions.ATTACHMENT}; filename="10_14_2021%20-%20invoice13.zip"',
        },
        content=file_content,
    )

    yield requests_mock


@pytest.fixture
def find_document_original_file_failure_request_mock(requests_mock, document_id):
    requests_mock.register_uri(
        "GET",
        f"http://localhost:8000/api/document/v1/documents/{document_id}/files",
        content=b'{"code":"document_file_not_found","message":"File 9135c4b8a84a4265a4a72f0212486b08.png not found"}',
        status_code=HTTPStatus.NOT_FOUND,
    )

    yield requests_mock


@pytest.fixture
def ner_get_parsed_data_from_textlines_success_request_mock():
    with request_mock.Mocker() as mock:
        mock.post(
            "http://localhost:8000/api/ner/v1/document/evaluate",
            json = NER_RESPONSE,
            )
        yield mock


@pytest.fixture
def ner_get_parsed_data_from_textlines_failure_request_mock(requests_mock):
    requests_mock.register_uri(
        "POST",
        "http://localhost:8000/api/ner/v1/document/evaluate",
        status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
    )


@pytest.fixture
def omr_extract_area_from_file_success_request_mock(requests_mock):
    with request_mock.Mocker() as mock:
        mock.post(
            "http://localhost:8000/api/omr/v1/extract_area",
            json = True,
            )
        yield mock


@pytest.fixture
def omr_extract_area_from_file_failure_request_mock(requests_mock):
    requests_mock.register_uri(
        "POST",
        "http://localhost:8000/api/omr/v1/extract_area",
        status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
    )


@pytest.fixture
def omr_extract_area_from_storage_success_request_mock(requests_mock):
    with request_mock.Mocker() as mock:
        mock.post(
            "http://localhost:8000/api/omr/v2/extract-area",
            json = OMR_RESPONSE,
            )
        yield mock


@pytest.fixture
def omr_extract_area_from_storage_failure_request_mock(requests_mock):
    requests_mock.register_uri(
        "POST",
        "http://localhost:8000/api/omr/v2/extract-area",
        status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
    )


@pytest.fixture
def tables_detect_tables_from_file_success_request_mock(requests_mock):
    with request_mock.Mocker() as mock:
        mock.post(
            "http://localhost:8000/api/tables/v1/file/detect",
            json = TABLES_RESPONSE,
            )
        yield mock


@pytest.fixture
def tables_detect_tables_from_file_failure_request_mock(requests_mock):
    requests_mock.register_uri(
        "POST",
        "http://localhost:8000/api/tables/v1/file/detect",
        status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
    )


@pytest.fixture
def tables_detect_tables_from_storage_success_request_mock(requests_mock):
    with request_mock.Mocker() as mock:
        mock.post(
            "http://localhost:8000/api/tables/v1/storage/detect",
            json = TABLES_RESPONSE,
            )
        yield mock


@pytest.fixture
def tables_detect_tables_from_storage_failure_request_mock(requests_mock):
    requests_mock.register_uri(
        "POST",
        "http://localhost:8000/api/tables/v1/storage/detect",
        status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
    )
