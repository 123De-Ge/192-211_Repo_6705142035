from unittest.mock import Mock
def test_called_with_arguments():
    mock = Mock()
    mock.charge(100, currency="USD")
    mock.charge.assert_called_with(100, currency="USD")
def test_call_count():
    mock = Mock()
    mock.log()
    mock.log()
    assert mock.log.call_count == 2