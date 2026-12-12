import json

import pytest

from sandboxapp.cli import main


def test_wordcount(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("one two three\nfour", encoding="utf-8")
    assert main(["wordcount", str(f)]) == 0
    assert capsys.readouterr().out.strip() == "4"


def test_wordcount_json(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("one two three\nfour", encoding="utf-8")
    assert main(["wordcount", str(f), "--json"]) == 0
    out = capsys.readouterr().out.strip()
    assert json.loads(out) == {"words": 4}


def test_wordcount_empty_file(tmp_path, capsys):
    f = tmp_path / "empty.txt"
    f.write_text("", encoding="utf-8")
    assert main(["wordcount", str(f)]) == 0
    assert capsys.readouterr().out.strip() == "0"


def test_stats(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("one two three\nfour five\n", encoding="utf-8")
    assert main(["stats", str(f)]) == 0
    out = capsys.readouterr().out
    assert out == "words: 5\nlines: 2\nchars: 24\n"


def test_stats_empty_file(tmp_path, capsys):
    f = tmp_path / "empty.txt"
    f.write_text("", encoding="utf-8")
    assert main(["stats", str(f)]) == 0
    out = capsys.readouterr().out
    assert out == "words: 0\nlines: 0\nchars: 0\n"


def test_requires_command():
    with pytest.raises(SystemExit):
        main([])


def test_unknown_command():
    with pytest.raises(SystemExit):
        main(["nope"])


def test_wordcount_missing_file(tmp_path, capsys):
    missing = tmp_path / "missing.txt"
    assert main(["wordcount", str(missing)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert str(missing) in captured.err


def test_stats_missing_file(tmp_path, capsys):
    missing = tmp_path / "missing.txt"
    assert main(["stats", str(missing)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert str(missing) in captured.err
