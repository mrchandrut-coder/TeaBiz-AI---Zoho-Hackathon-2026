from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select,func
from pydantic import BaseModel
from .config import settings
from .db import Base,engine,get_db
from .models import Product,Sale
from .security import token_for,verify_password,hash_password
from .zoho import access_token,creator_insert
app=FastAPI(title="TeaBiz AI | Zoho Hackathon",version="1.0.0",description="Offline-first POS + business analytics + Zoho Creator integration")
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.CORS_ORIGINS.split(",")],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
Base.metadata.create_all(bind=engine)
class Login(BaseModel): username:str; password:str
class SaleIn(BaseModel): id:str; timestamp:str; items:list; total:float; payment:dict
class ProductIn(BaseModel): name:str; price:float; stock:float=0; low_stock_at:float=10
@app.get("/health")
def health(): return {"ok":True,"service":"TeaBiz AI","zoho_configured":bool(settings.ZOHO_CLIENT_ID and settings.ZOHO_REFRESH_TOKEN)}
@app.post("/api/v1/auth/login")
def login(x:Login):
    if x.username!=settings.ADMIN_USERNAME or x.password!=settings.ADMIN_PASSWORD: raise HTTPException(401,"Invalid login")
    return {"access_token":token_for(x.username),"token_type":"bearer"}
@app.get("/api/v1/products")
def products(db:Session=Depends(get_db)): return db.scalars(select(Product)).all()
@app.post("/api/v1/products")
def add_product(x:ProductIn,db:Session=Depends(get_db)):
    p=Product(**x.model_dump()); db.add(p); db.commit(); db.refresh(p); return p
@app.post("/api/v1/sales/sync")
def sync_sale(x:SaleIn,db:Session=Depends(get_db)):
    old=db.scalar(select(Sale).where(Sale.sale_id==x.id))
    if old:return {"success":True,"duplicate":True,"saleId":x.id}
    s=Sale(sale_id=x.id,timestamp=x.timestamp,items=x.items,total=x.total,payment=x.payment)
    db.add(s); db.commit(); return {"success":True,"duplicate":False,"saleId":x.id}
@app.get("/api/v1/sales")
def sales(db:Session=Depends(get_db)): return db.scalars(select(Sale).order_by(Sale.id.desc())).all()
@app.get("/api/v1/analytics/summary")
def summary(db:Session=Depends(get_db)):
    count=db.scalar(select(func.count(Sale.id))) or 0
    revenue=db.scalar(select(func.sum(Sale.total))) or 0
    return {"sales_count":count,"revenue":round(revenue,2),"product_count":db.scalar(select(func.count(Product.id))) or 0}
@app.get("/api/v1/inventory/low-stock")
def low_stock(db:Session=Depends(get_db)): return db.scalars(select(Product).where(Product.stock<=Product.low_stock_at)).all()
@app.get("/api/v1/integrations/zoho/status")
def zoho_status(): return {"configured":bool(settings.ZOHO_CLIENT_ID and settings.ZOHO_CLIENT_SECRET and settings.ZOHO_REFRESH_TOKEN),"region":settings.ZOHO_ACCOUNTS_URL,"creator_owner_set":bool(settings.ZOHO_CREATOR_OWNER),"app_set":bool(settings.ZOHO_CREATOR_APP)}
@app.post("/api/v1/integrations/zoho/test")
async def zoho_test():
    try: await access_token(); return {"ok":True,"message":"Zoho OAuth refresh succeeded"}
    except Exception as e: raise HTTPException(400,str(e))
@app.post("/api/v1/integrations/zoho/sales/{sale_id}")
async def push_sale(sale_id:str,db:Session=Depends(get_db)):
    s=db.scalar(select(Sale).where(Sale.sale_id==sale_id))
    if not s: raise HTTPException(404,"Sale not found")
    try: result=await creator_insert({"Sale_ID":s.sale_id,"Sale_Date":s.timestamp,"Total":s.total,"Payment_Method":str(s.payment),"Items_JSON":str(s.items)})
    except Exception as e: raise HTTPException(502,f"Zoho sync failed: {e}")
    return {"ok":True,"zoho":result}
