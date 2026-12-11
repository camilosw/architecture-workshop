"""REPOSITORIES layer (data access).

Job: save and read data. This is the ONLY layer that knows where the data
lives.

For now the data lives in a Python list in memory (it is lost every time
the server restarts). In step 3 we will replace this with a real
PostgreSQL database, and only THIS file will need to change.
"""

_incidents = []  # our "database" for now
_next_id = 1


def get_all():
    return _incidents


def add(incident: dict):
    global _next_id
    incident["id"] = _next_id
    _next_id += 1
    _incidents.append(incident)
    return incident
