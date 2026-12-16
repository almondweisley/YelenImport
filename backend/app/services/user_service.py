from datetime import datetime, timedelta, timezone

from bson import ObjectId
from bson.errors import InvalidId
from jose import jwt 
from passlib.context import CryptContext

from app.core.config import settings
from app.services.product_service import to_out

pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")


def create_user(db, data):
    data["email"] = data["email"].lower()
    if db.users.find_one({"email": data["email"]}):
        return None
    data["password_hash"] = pwd_context.hash(data.pop("password"))
    data["role"] = "customer"
    data["created_at"] = datetime.now(timezone.utc)
    db.users.insert_one(data)
    return to_out(data)


def authenticate(db, email, password):
    user = db.users.find_one({"email": email.lower()})
    if user is None:
        return None
    if not pwd_context.verify(password, user["password_hash"]):
        return None
    return to_out(user)


def create_token(user_id):
    expires = datetime.now(timezone.utc) + timedelta(hours=24)
    payload = {"sub": user_id, "exp": expires}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')


def get_user(db, user_id):
    try:
        object_id = ObjectId(user_id)
    except InvalidId:
        return None
    doc = db.users.find_one({"_id": object_id})
    if doc is None:
        return None
    return to_out(doc)

