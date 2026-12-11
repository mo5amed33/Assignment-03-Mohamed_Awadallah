from numb3rs import validate


def test_format():
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.0") == True
    assert validate("1.2.3") == False
    assert validate("1.2.3.4.5") == False
    assert validate("cat") == False


def test_range():
    assert validate("256.1.1.1") == False
    assert validate("1.256.1.1") == False
    assert validate("1.1.256.1") == False
    assert validate("1.1.1.256") == False
    assert validate("192.168.001.1") == False
