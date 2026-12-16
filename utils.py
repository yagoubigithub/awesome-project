from pwdlib import PasswordHash



def hash_password(password : str):
    return PasswordHash.recommended().hash(password)
    

def verify(plan_password : str , hash_password : str):
    return PasswordHash.recommended().verify(plan_password , hash_password)