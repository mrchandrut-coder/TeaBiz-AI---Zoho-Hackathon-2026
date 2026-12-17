import jwt
from datetime import datetime,timedelta,timezone
from pwdlib import PasswordHash
from .config import settings
password_hash=PasswordHash.recommended()
def hash_password(p): return password_hash.hash(p)
def verify_password(p,h): return password_hash.verify(p,h)
def token_for(username):
    return jwt.encode({"sub":username,"exp":datetime.now(timezone.utc)+timedelta(minutes=settings.JWT_EXPIRE_MINUTES)},settings.JWT_SECRET,algorithm="HS256")
