# tests/test_infoman.py
import json
from pathlib import Path

# import functions from infoman.py
from infoman import normalize_hobbies, save_person, format_person, load_all

def test_normalize_hobbies():
    assert normalize_hobbies(" a , , b ") == ["a", "b"]
    assert normalize_hobbies("") == []
    assert normalize_hobbies(None) == []

def test_save_and_load(tmp_path):
    person = {"name": "Test", "age": 30, "city": "Nowhere", "hobbies": ["x","y"]}
    path = tmp_path / "testdata.json"
    save_person(person, path)
    data = json.loads(path.read_text(encoding="utf8"))
    assert isinstance(data, list)
    assert data[0]["name"] == "Test"

def test_format_person_contains_fields():
    p = {"name":"A","age":1,"city":"B","hobbies":["c"]}
    s = format_person(p)
    assert "PERSONAL INFORMATION MANAGER" in s
    assert "Name:" in s
    assert "Hobbies:" in s
