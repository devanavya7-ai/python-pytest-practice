from calculator import main, read_number


def test_read_number_retries_until_valid(monkeypatch, capsys):
    answers = iter(["abc", "", "4.5"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    assert read_number("Number: ") == 4.5
    assert "Invalid number" in capsys.readouterr().out


def test_full_session(monkeypatch, capsys):
    # 1 = Add, first=2, second=3, 0 = Exit
    answers = iter(["1", "2", "3", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    main()
    out = capsys.readouterr().out
    assert "Result: 2 + 3 = 5" in out
    assert "Goodbye!" in out