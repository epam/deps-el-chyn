import pytest
from deps_el_chyn.domain.exceptions import AuthError
from deps_el_chyn.infrastructure.services.proxies import FindDocumentFileError


def test_init__api_key_not_provided__error(document_proxy, set_document_url):
    with pytest.raises(AuthError):
        document_proxy()


@pytest.mark.usefixtures("set_document_url", "set_api_key")
class TestDocumentProxy:
    def test_init__all_provided__inited(self, document_proxy, document_url, api_key):
        proxy = document_proxy()

        assert proxy._base_url == document_url
        assert proxy._api_key == api_key

    def test_get_document_files__file_exists__gotten(
        self,
        document_proxy,
        find_document_original_file_success_request_mock,
        document_id,
        file_name,
        file_content,
    ):
        file = document_proxy().find_document_original_file(document_id=document_id)

        assert file.name == file_name
        assert file.content == file_content

    def test_get_document_files__file_doesnt_exist__error(
        self,
        document_proxy,
        find_document_original_file_failure_request_mock,
        document_id,
    ):
        with pytest.raises(FindDocumentFileError):
            document_proxy().find_document_original_file(document_id=document_id)

    def test_get_document_files__wrong_content_disposition__error(
        self,
        document_proxy,
        find_document_original_file_success_request_mock_with_attachment_content_disposition,
        document_id,
    ):
        with pytest.raises(NotImplementedError):
            document_proxy().find_document_original_file(document_id=document_id)
