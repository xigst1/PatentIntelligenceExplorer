from unittest.mock import Mock

import pytest

from patents.dry_run import estimate


def test_estimate_only():
    client = Mock()
    client.query.return_value.total_bytes_processed = 123
    assert estimate(client, "DEMO") == 123
    client.query.assert_called_once()
    config = client.query.call_args.kwargs["job_config"]
    assert config.dry_run is True
    assert config.use_query_cache is False
    assert config.query_parameters[0].value == "DEMO"


def test_missing_estimate_is_not_zero():
    client = Mock()
    client.query.return_value.total_bytes_processed = None
    with pytest.raises(RuntimeError, match="scan estimate"):
        estimate(client, "DEMO")
