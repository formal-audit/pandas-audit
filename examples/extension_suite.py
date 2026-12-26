"""Exercise pandas' extension dtype tests with the nullable integer dtype."""

import pandas as pd
import pytest
from pandas.tests.extension import base


@pytest.fixture
def dtype():
    return pd.Int64Dtype()


@pytest.fixture
def data(dtype):
    return pd.array(range(10), dtype=dtype)


@pytest.fixture
def data_missing(dtype):
    return pd.array([pd.NA, 7], dtype=dtype)


class TestNullableIntegerDtype(base.BaseDtypeTests):
    """Run the inherited dtype contract using the local fixtures."""
