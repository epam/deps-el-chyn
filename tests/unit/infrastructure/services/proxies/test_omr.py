import pytest
from io import BytesIO

from deps_el_chyn.infrastructure.services.proxies import OMRExtractionError


@pytest.mark.usefixtures("set_omr_url", "set_api_key")
class TestOMRProxy:
    def test_extract_area_from_file__success(self, omr_proxy, omr_extract_area_from_file_success_request_mock, file_content, area):
        omr_proxy().extract_area_from_file(area=area, file=BytesIO(file_content))

        assert omr_extract_area_from_file_success_request_mock.called

    def test_extract_area_from_file__error(self, omr_proxy, omr_extract_area_from_file_failure_request_mock, file_content, area):
        with pytest.raises(OMRExtractionError):
            omr_proxy().extract_area_from_file(area=area, file=BytesIO(file_content))

    def test_extract_area_from_storage__success(self, omr_proxy, omr_extract_area_from_storage_success_request_mock, area, blob_file):
        expected_body = {
            "area": area,
            "blobFile": blob_file
            }
        omr_proxy().extract_area_from_storage(area=area, blob_file=blob_file)

        assert omr_extract_area_from_storage_success_request_mock.called
        assert omr_extract_area_from_storage_success_request_mock.last_request.json() == expected_body

    def test_extract_area_from_storage__error(self, omr_proxy, omr_extract_area_from_storage_failure_request_mock, area, blob_file):
        with pytest.raises(OMRExtractionError):
            omr_proxy().extract_area_from_storage(area=area, blob_file=blob_file)
