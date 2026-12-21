import pytest

from scratch.greet import greet, main


def test_greet_default():
    assert greet() == "Hello, world!"


def test_greet_name():
    assert greet("Ada") == "Hello, Ada!"


def test_main_prints_the_greeting(capsys):
    assert main(["Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_main_shout(capsys):
    assert main(["--shout", "Ada"]) == 0
    assert capsys.readouterr().out == "HELLO, ADA!\n"


def test_main_whisper(capsys):
    assert main(["--whisper", "Ada"]) == 0
    assert capsys.readouterr().out == "hello, ada!\n"


def test_main_whisper_and_shout_conflict(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--whisper", "--shout", "Ada"])
    assert exc.value.code != 0
    assert "not allowed with" in capsys.readouterr().err


def test_main_times_default(capsys):
    assert main(["Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_main_times_three(capsys):
    assert main(["--times", "3", "Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada!\n" * 3


def test_main_times_with_shout(capsys):
    assert main(["--shout", "--times", "2", "Ada"]) == 0
    assert capsys.readouterr().out == "HELLO, ADA!\n" * 2


@pytest.mark.parametrize("bad", ["0", "-1"])
def test_main_times_rejects_less_than_one(bad, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--times", bad, "Ada"])
    assert exc.value.code != 0
    err = capsys.readouterr().err
    assert "at least 1" in err
    assert f"got {bad}" in err
