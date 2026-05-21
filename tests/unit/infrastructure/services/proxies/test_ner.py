import pytest

from deps_el_chyn.infrastructure.services.proxies import NERExtractionError


EXPECTED_BODY = {
    "ocrData": [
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
                "confidence": 0.9295389556884766}
                ]
                }
                ],
    "sourceId": "64880c59a8604099b376c4f469c1cf59"
}


@pytest.mark.usefixtures("set_ner_url", "set_api_key")
class TestNERProxy:
    def test_get_parsed_data_from_textlines__success(self, ner_proxy, ner_get_parsed_data_from_textlines_success_request_mock, ocr_data, source_id):
        ner_proxy().get_parsed_data_from_textlines(ocr_data=ocr_data, source_id=source_id)

        assert ner_get_parsed_data_from_textlines_success_request_mock.called
        assert ner_get_parsed_data_from_textlines_success_request_mock.last_request.json() == EXPECTED_BODY

    def test_get_parsed_data_from_textlines__error(self, ner_proxy, ner_get_parsed_data_from_textlines_failure_request_mock, ocr_data, source_id):
        with pytest.raises(NERExtractionError):
            ner_proxy().get_parsed_data_from_textlines(ocr_data=ocr_data, source_id=source_id)
