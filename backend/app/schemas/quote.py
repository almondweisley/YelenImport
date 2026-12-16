from pydantic import BaseModel
from datetime import datetime
from enum import Enum
from typing import Optional

class QuoteStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

#client requests
class QuoteCreate(BaseModel):
    product_id: str
    quantity: int
    message: Optional[str] = None

#admin aupdates
class QuoteUpdate(BaseModel):
    status: Optional[QuoteStatus] = None # pending, approve, rejected
    price: Optional[float] = None

#What gets returned
class QuoteOut(BaseModel):
    id: str
    user_id: str
    product_id: str
    quantity: int
    status: Optional[QuoteStatus] = None
    message: Optional[str] = None
    price: Optional[float] = None
    created_at: datetime

