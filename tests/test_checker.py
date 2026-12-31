"""The checker must keep moving when web searches are blocked."""
from leadfinder import verify, worker


class Blocked:
    def search(self, query, region):
        return None


def lead(**kw):
    return {"id": "1", "name": "Asha Dental", "category": "dentist", "country": "IN", "city": "Bengaluru",
            "website_status": "unknown", "website": "http://ashadental.example", **kw}


def test_dead_site_is_saved_without_a_search(monkeypatch):
    monkeypatch.setattr(verify, "audit", lambda *a: {"status": "dead", "issues": ["Website not opening"], "website": a[0]})
    monkeypatch.setattr(verify, "guess_site", lambda lead: None)
    r = verify.check(lead(), Blocked())
    assert r["website_status"] == "dead" and r["verified"] is False


def test_no_website_still_needs_a_search(monkeypatch):
    monkeypatch.setattr(verify, "guess_site", lambda lead: None)
    assert verify.check(lead(website_status="none", website=None), Blocked()) is None


def test_round_that_saves_nothing_does_not_stop_the_run(monkeypatch):
    class DB:
        def next_checks(self, limit, priority, country=None):
            return [lead()] if priority == 2 else []

        def save_checks(self, rows):
            assert rows == []

    monkeypatch.setattr(verify, "check", lambda *a: None)
    assert worker.check_some(DB(), None, float("inf")) == 1
