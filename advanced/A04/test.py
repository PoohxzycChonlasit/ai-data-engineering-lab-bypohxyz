def verify(m):
    events = [
        {"op": "I", "id": 1, "value": 100},
        {"op": "I", "id": 2, "value": 200},
        {"op": "U", "id": 1, "value": 150},
        {"op": "D", "id": 2, "value": None},
        {"op": "D", "id": 99, "value": None},
    ]
    assert m.apply_cdc(events) == {1: 150}
