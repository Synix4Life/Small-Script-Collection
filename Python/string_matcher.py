def string_match(text: str, matching: str) -> bool:
    """
    Method that looks if 'matching' string is a substring of 'text'
    :param text Main string
    :param matching String to seek for a match
    :return Is 'matching' a substring of 'text'
    :raises ValueError If 'matching' is longer than 'text'
    """
    if len(text) < len(matching):
        raise ValueError("Matching shall be shorter or equal in length to text")
    for i in range(0, len(text) - len(matching) + 1):
        if(text[i:len(matching)+i] == matching):
            return True
    return False
