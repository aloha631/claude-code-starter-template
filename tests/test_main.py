"""
Tests for main module
"""
import sys
sys.path.insert(0, 'src')

from utils import hello_world, add_numbers

def test_hello_world():
    """Test hello_world function"""
    assert hello_world() == "Hello World!"

def test_add_numbers():
    """Test add_numbers function"""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0
