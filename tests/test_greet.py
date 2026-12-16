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
