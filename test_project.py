from project import *


# Test has_char function
def test_has_char():
    assert has_char("PassWord", UPPER) == True
    assert has_char("PassWord", LOWER) == True
    assert has_char("PassWord", DIGITS) == False
    assert has_char("PassW0rd", DIGITS) == True
    assert has_char("PassWord", SPECIAL) == False
    assert has_char("Pass_Word", SPECIAL) == True


# Test check_password function
def test_check_password():
    assert check_password("PassWord") == "\033[1;48;5;52mExtremely weak\033[0m"
    assert check_password("asdsd") == "\033[1;48;5;160mWeak\033[0m"
    assert check_password("asdgfd") == "\033[1;48;5;214mReasonable\033[0m"
    assert check_password("as#12$") == "\033[1;48;5;34mStrong\033[0m"
    assert check_password("This_1z_cs50") == "\033[1;48;5;22mVery strong\033[0m"


# Test generate_password function
def test_generate_password():
    # Check add digits, special and upper
    passwd = generate_password(12, True, True, True)

    assert len(passwd) == 12
    assert has_char(passwd, DIGITS) == True
    assert has_char(passwd, SPECIAL) == True
    assert has_char(passwd, UPPER) == True

    # Check without adding digits, special, and upper
    passwd = generate_password(16, False, False, False)

    assert len(passwd) == 16
    assert has_char(passwd, DIGITS) == False
    assert has_char(passwd, SPECIAL) == False
    assert has_char(passwd, UPPER) == False
