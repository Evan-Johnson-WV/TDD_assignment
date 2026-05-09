import re


def check_pwd(pwd):
    if len(pwd) > 7 and len(pwd) < 21:
        a = re.compile('[a-z]')
        if a.search(pwd) is None:
            return False
        b = re.compile('[A-Z]')
        if b.search(pwd) is None:
            return False
        c = re.compile('[0-9]')
        if c.search(pwd) is None:
            return False
        strings = '[~`!@#$%^&*()_+-=]'
        for ch in pwd:
            if ch in strings:
                return True
        return False
    return False
