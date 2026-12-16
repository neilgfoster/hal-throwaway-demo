from greeter import greet


def test_greet_names_the_person():
    assert greet("Ada") == "Hello, Ada"


def test_greet_calls_an_empty_name_friend():
    assert greet("") == "Hello, friend"
