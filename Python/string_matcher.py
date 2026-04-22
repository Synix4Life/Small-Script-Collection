def string_match(text: str, matching: str) -> bool:
    """
    Method that looks if 'matching' string is a substring of 'text'
    
    Parameters
    ----------
    text : str
        Main string
    matching : str
        String to seek if it is in text

    Return
    ------
    bool :
        Is 'matching' a substring of 'text'
    
    Raises
    ------
    ValueError :
        If 'matching' is longer than 'text'
    """
    if len(text) < len(matching):
        raise ValueError("Matching shall be shorter or equal in length to text")
    for i in range(0, len(text) - len(matching) + 1):
        if(text[i:len(matching)+i] == matching):
            return True
    return False
