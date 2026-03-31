from unittest.mock import MagicMock

import pytest


@pytest.fixture
def mock_config() -> MagicMock:
    config = MagicMock()
    config.logger = MagicMock()
    return config
