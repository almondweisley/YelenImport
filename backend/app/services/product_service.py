from datetime import datetime, timezone

from bson import ObjectId 
from bson.errors import InvalidId


def to_out(doc):
    doc["id"] = str(doc.pop("_id"))
    return doc


def create_product(db, data):
    now = datetime.now(timezone.utc)
    data["created_at"] = now
    data["updated_at"] = now
    db.products.insert_one(data)
    return to_out(data)



def list_products(db):
    return [to_out(doc) for doc in db.products.find()]

def get_product(db, product_id):
    try:
        object_id = ObjectId(product_id)
    except InvalidId:
        return None
    doc = db.products.find_one({"_id": object_id})
    if doc is None:
        return None
    return to_out(doc)