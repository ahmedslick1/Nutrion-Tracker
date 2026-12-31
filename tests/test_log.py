from log import log


def test_log(monkeypatch):
    inputs = iter(["12/30/2026", "Chicken", "400", "1", "0", "25", "0", "0"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    log()