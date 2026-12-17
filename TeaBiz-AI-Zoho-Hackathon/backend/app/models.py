from sqlalchemy import String, Float, DateTime, JSON, Integer
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone
from .db import Base
class Product(Base):
    __tablename__="products"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String(120),unique=True,index=True)
    price:Mapped[float]=mapped_column(Float,default=0)
    stock:Mapped[float]=mapped_column(Float,default=0)
    low_stock_at:Mapped[float]=mapped_column(Float,default=10)
class Sale(Base):
    __tablename__="sales"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    sale_id:Mapped[str]=mapped_column(String(100),unique=True,index=True)
    timestamp:Mapped[str]=mapped_column(String(80))
    items:Mapped[list]=mapped_column(JSON)
    total:Mapped[float]=mapped_column(Float)
    payment:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
