from unittest.mock import Mock

import pytest

from patents.corpus import CORE, plan, validate


def test_fixed_graph_and_unique_sample():
    assert len(set(CORE)) == len(CORE) == 19
    ids = list(CORE) + [f"DEMO-{i}" for i in range(81)]
    validate(ids)
    with pytest.raises(ValueError):
        validate(ids[:-1] + [ids[0]])
    with pytest.raises(ValueError):
        validate(ids[1:] + ["DEMO-X"])


def test_budget_blocks_execution():
    client = Mock()
    client.query.return_value.total_bytes_processed = 51 * 2**30
    with pytest.raises(ValueError, match="exceeds cap"):
        plan(client, "SELECT 1", [], 50, True)
    client.query.assert_called_once()
    assert client.query.call_args.kwargs["job_config"].dry_run


def test_execution_sets_hard_cap():
    client = Mock()
    client.query.return_value.total_bytes_processed = 1
    plan(client, "SELECT 1", [], 50, True)
    assert client.query.call_count == 2
    assert client.query.call_args.kwargs["job_config"].maximum_bytes_billed == 50 * 2**30
