def test_valid_login():
    username = "chinenye"
    password = "python123"

    assert username == "chinenye"
    assert password == "python123"


def test_invalid_password():
    password = "wrong123"

    assert password != "python123"


def test_invalid_username():
    username = "wronguser"

    assert username != "chinenye"
