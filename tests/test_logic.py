from experiment import plan
import pytest

def test_sample_size():
    assert plan(.15,.01)>plan(.15,.02)
    assert plan(.15,.02)>plan(.15,.02,looks=1)
    with pytest.raises(ValueError): plan(.99,.02)
