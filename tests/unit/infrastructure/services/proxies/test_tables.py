import pytest
from io import BytesIO

from deps_el_chyn.infrastructure.services.proxies import TableDetectionError


@pytest.mark.usefixtures("set_tables_url", "set_api_key")
class TestTablesProxy:
    def test_detect_tables_from_file__success(self, tables_proxy, file_content, tables_detect_tables_from_file_success_request_mock):
        tables_proxy().detect_tables_from_file(file=BytesIO(file_content))

        assert tables_detect_tables_from_file_success_request_mock.called

    def test_detect_tables_from_file__error(self, tables_proxy, tables_detect_tables_from_file_failure_request_mock, file_content):
        with pytest.raises(TableDetectionError):
            tables_proxy().detect_tables_from_file(file=BytesIO(file_content))

    def test_detect_tables_from_storage__success(self, tables_proxy, tables_detect_tables_from_storage_success_request_mock, blob_file, area):
        expected_body = {
            "ocrEngine": "TESSERACT",
            "tableDetectionEngine": "DEPS_DETECTOR",
            "language": "eng",
            "area": area,
            "blobFile": blob_file,
            "transformations": None,
            "sourceId": None
        }

        tables_proxy().detect_tables_from_storage(blob_file=blob_file, area=area)

        assert tables_detect_tables_from_storage_success_request_mock.called
        assert tables_detect_tables_from_storage_success_request_mock.last_request.json() == expected_body

    def test_detect_tables_from_storage__error(self, tables_proxy, tables_detect_tables_from_storage_failure_request_mock, blob_file, area):
        with pytest.raises(TableDetectionError):
            tables_proxy().detect_tables_from_storage(blob_file=blob_file, area=area)
