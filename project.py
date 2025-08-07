import argparse
import getpass
from math import log2
import random
import string
from sys import exit


UPPER = string.ascii_uppercase
LOWER = string.ascii_lowercase
DIGITS = string.digits
SPECIAL = string.punctuation


def main():
    # Initialize command-line parser
    parser = argparse.ArgumentParser(prog="project", description="Password generator and checker")

    # Add generator command-line arguments
    gen = parser.add_argument_group("Generate")
    gen.add_argument("-g", "--generate", action="store_true", help="Generate new password")
    gen.add_argument("-l", "--length", help="Password length")
    gen.add_argument("-d", "--digits", action="store_true", help="Add digits to password")
    gen.add_argument("-s", "--special", action="store_true",
                     help="Add special characters to password")
    gen.add_argument("-u", "--upper", action="store_true", help="Add uppercase letters to password")

    # Add checker command-line arguments
    chk = parser.add_argument_group("Check")
    chk.add_argument("-c", "--check", action="store_true", help="Check password")

    args = parser.parse_args()

    # Generate password
    if args.generate:
        try:
            ln: int = int(args.length)
        except ValueError:
            exit("Length must be integer")

        dg: bool = args.digits
        sp: bool = args.special
        upp: bool = args.upper
        
        print(generate_password(ln, dg, sp, upp))

    elif args.check:
        password: str = getpass.getpass("Password: ")
        
        print(check_password(password))
    

def generate_password(length: int, digits: bool = True, special: bool = True, upper: bool = True) -> str:
    """
        Generate a new password
        :param: length: specify password length
        :param: digits: Add number to password
        :param: special: Add special characters to password
        :param: upper: Add uppercase letters to password
        :type: length: int
        :type: digits: bool
        :type: special: bool
        :type: upper: bool
        :rtype: str
        :return: New generated password
    """

    characters: str = LOWER
    has_digits: bool = False
    has_special: bool = False
    has_upper: bool = False
    is_valid: bool = False
    passwd: str = ""

    # Add uppercase
    if upper:
        characters += UPPER

    # Add digits
    if digits:
        characters += DIGITS
    
    # Add special characters
    if special:
        characters += SPECIAL

    # Generate password
    while not is_valid or len(passwd) < length:
        # Get random char and store to password
        ch = random.choice(characters)
        passwd += ch

        # Check found digits
        if ch in DIGITS:
            has_digits = True
        elif ch in SPECIAL:  # Check found special
            has_special = True
        elif ch in UPPER:
            has_upper = True
            
        # Check if valid password
        is_valid = True

        if digits:
            is_valid = has_digits
        
        if special:
            is_valid = is_valid and has_special
        
        if upper:
            is_valid = is_valid and has_upper
        
        # Invalid and exceed the valid length
        if len(passwd) >= length and not is_valid:
            passwd = ""
    
    return passwd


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
    n: int = 0

    if has_char(password, UPPER):  # Add uppercase letters
        n += len(UPPER)
    if has_char(password, LOWER):  # Add lowercase letters
        n += len(LOWER)
    if has_char(password, DIGITS):  # Add digits
        n += len(DIGITS)
    if has_char(password, SPECIAL):  # Add special
        n += len(SPECIAL)
   
    # E = L * log2(N)
    strength: int = int(len(password) * log2(n))

    if strength <= 10:
        return "\033[1;48;5;52mExtremely weak\033[0m"
    elif strength <= 25:
        return "\033[1;48;5;160mWeak\033[0m"
    elif strength <= 35:
        return "\033[1;48;5;214mReasonable\033[0m"
    elif strength <= 40:
        return "\033[1;48;5;34mStrong\033[0m"
    elif strength >= 60:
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