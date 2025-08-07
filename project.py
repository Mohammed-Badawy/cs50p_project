from math import log2
import random
import string


UPPER = string.ascii_uppercase
LOWER = string.ascii_lowercase
DIGITS = string.digits
SPECIAL = string.punctuation


def main():
    ...


def check_password(password: str) -> str:
    """
        Check password strength
        :param: password: password to be checked
        :type: password: str
        :rtype: str
        :return: Password strength
    """
    
    # Check if a dictionary password leaked
    with open("passwords.txt", "r") as file:
        for p in file:
            if password == p.strip():
                return "\033[1;48;5;52mExtremely weak\033[0m"
    
    # size of charset
    n = 0

    if has_char(password, UPPER):  # Add uppercase letters
        n += len(UPPER)
    if has_char(password, LOWER):  # Add lowercase letters
        n += len(LOWER)
    if has_char(password, DIGITS):  # Add digits
        n += len(DIGITS)
    if has_char(password, SPECIAL):  # Add special
        n += len(SPECIAL)
   
    # E = L * log2(N)
    strength = int(len(password) * log2(n))
    
    if strength < 10:
        return "\033[1;48;5;52mExtremely weak\033[0m"
    elif strength < 25:
        return "\033[1;48;5;160mWeak\033[0m"
    elif strength < 35:
        return "\033[1;48;5;214mReasonable\033[0m"
    elif strength < 40:
        return "\033[1;48;5;34mStrong\033[0m"
    elif strength > 60:
        return "\033[1;48;5;22mVery strong\033[0m"


# Check text is in pattern
def has_char(text: str, pattern: str) -> bool:
    """
        Check text contains chars from pattern
        :param: text: string text
        :param: pattern: A string of chars
        :type: text: str
        :type: pattern: str
        :rtype: bool
        :return: True if text contains chars from pattern, otherwise False
    """  
    for ch in text:
        if ch in pattern:
            return True  # Found
        
    # Not found
    return False


if __name__ == "__main__":
    main()