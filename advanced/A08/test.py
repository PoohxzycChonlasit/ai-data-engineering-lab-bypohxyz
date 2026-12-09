def verify(m):
    events = [
        {"id": "e1", "event_time": 10},
        {"id": "e2", "event_time": 15},
        {"id": "e2", "event_time": 15},
        {"id": "e3", "event_time": 13},
        {"id": "e4", "event_time": 9},
    ]
    assert m.process_stream(events, allowed_lateness=3) == (["e1", "e2", "e3"], ["e4"])
