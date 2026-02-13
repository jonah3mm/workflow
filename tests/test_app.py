"""Tests for the application."""
from src.app import hello, add

def test_hello():
    """Test hello function."""
    assert hello() == "world"

def test_add():
    """Test add function."""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
