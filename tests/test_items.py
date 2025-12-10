import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_item():
    # TODO: students fill this out
    pass

def test_get_item():
    pass

def test_list_items():
    pass

def test_update_item():
    pass

def test_delete_item():
    pass

def test_get_nonexistent_item_returns_404():
    pass

