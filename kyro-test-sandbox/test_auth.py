import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from auth_service import hash_password

def test_hash_password_returns_string():
    result = hash_password("testpassword")
    assert isinstance(result, str)

def test_hash_password_not_empty():
    result = hash_password("testpassword")
    assert len(result) > 0