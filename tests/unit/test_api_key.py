import os

from deps_el_chyn.settings import Settings


def test_api_key_is_not_in_env__none_returned(containers):
    assert containers.config.api_key() is None


def test_api_key_is_in_env__api_key_returned(containers):
    api_key = "api-key"
    os.environ["API_KEY"] = api_key
    settings = Settings()
    containers.config.from_pydantic(settings)

    assert containers.config.api_key() == api_key

    del os.environ["API_KEY"]
    settings = Settings()
    containers.config.from_pydantic(settings)
