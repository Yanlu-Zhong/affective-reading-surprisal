import pandas as pd
import pytest
from affective_reading.simulation import simulate_reading_data
from affective_reading.validation import validate_reading_data, ValidationError


def test_simulated_data_validates():
    summary = validate_reading_data(simulate_reading_data())
    assert summary["participants"] == 18
    assert summary["texts"] == 4
    assert summary["tokens"] > 80


def test_duplicate_participant_token_is_rejected():
    df = simulate_reading_data()
    bad = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    with pytest.raises(ValidationError):
        validate_reading_data(bad)
