import pytest

from sandboxapp.cli import main


def test_wordcount(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("one two three\nfour", encoding="utf-8")
    assert main(["wordcount", str(f)]) == 0
    assert capsys.readouterr().out.strip() == "4"


def test_wordcount_empty_file(tmp_path, capsys):
    f = tmp_path / "empty.txt"
    f.write_text("", encoding="utf-8")
    assert main(["wordcount", str(f)]) == 0
    assert capsys.readouterr().out.strip() == "0"


def test_requires_command():
    with pytest.raises(SystemExit):
        main([])


def test_unknown_command():
    with pytest.raises(SystemExit):
        main(["nope"])
