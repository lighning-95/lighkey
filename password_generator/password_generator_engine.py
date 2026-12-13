import string, secrets
   
def password_generate(target_length: int = 18, uri_safe: bool = False) -> str:
    """ 
    Generates a cryptographically strong random Password.
    target_length must be between 4 and 256, otherwise it will raise error
    """
   
    if (target_length < 4):
        raise ValueError("Passwords can't be generated below length of 4 characetrs")
    if (target_length > 256): 
        raise ValueError("Passwords can't be generated above length of 256 characetrs")
  
    symbols: str = string.punctuation

    if (uri_safe):
        symbols: str = "-_.~"
  
    chars: list = list(f"{
            string.ascii_lowercase 
            + string.ascii_uppercase
            + string.digits 
            + symbols
        }") 
      
    generated_password: str = ""
  
    generated_password += secrets.choice(string.ascii_uppercase)
    generated_password += secrets.choice(string.ascii_lowercase)
    generated_password += secrets.choice(string.digits)
    generated_password += secrets.choice(symbols)
  
    for _ in range(target_length - 4): 
        secrets.SystemRandom().shuffle(chars)
        generated_password += secrets.choice(chars)
 
    final_password: list = list(generated_password)
    secrets.SystemRandom().shuffle(final_password)
 
    return "".join(final_password)
 
 

