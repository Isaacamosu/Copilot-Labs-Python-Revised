import json
import os
import sys
# Ensure project root is on sys.path so tests can import the album_api package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from album_api import app as album_app


def test_list_albums():
    client = album_app.test_client()
    resp = client.get('/albums')
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)


def test_create_and_delete_album():
    client = album_app.test_client()
    new = {"title": "Test Album", "artist": "Tester", "year": 2025}
    resp = client.post('/albums', json=new)
    assert resp.status_code == 201
    created = resp.get_json()
    assert created["title"] == new["title"]

    # delete
    resp2 = client.delete(f'/albums/{created["id"]}')
    assert resp2.status_code == 204
