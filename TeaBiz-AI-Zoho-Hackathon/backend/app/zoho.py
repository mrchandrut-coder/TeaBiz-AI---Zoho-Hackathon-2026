import httpx
from .config import settings
async def access_token():
    if not all([settings.ZOHO_CLIENT_ID,settings.ZOHO_CLIENT_SECRET,settings.ZOHO_REFRESH_TOKEN]):
        raise RuntimeError("Zoho OAuth credentials are not configured. Follow docs/ZOHO-CONNECT.md.")
    async with httpx.AsyncClient(timeout=25) as c:
        r=await c.post(settings.ZOHO_ACCOUNTS_URL+"/oauth/v2/token",data={
          "refresh_token":settings.ZOHO_REFRESH_TOKEN,"client_id":settings.ZOHO_CLIENT_ID,
          "client_secret":settings.ZOHO_CLIENT_SECRET,"grant_type":"refresh_token"})
        r.raise_for_status(); return r.json()["access_token"]
async def creator_insert(form_data):
    token=await access_token()
    url=f"{settings.ZOHO_API_DOMAIN}/creator/v2.1/data/{settings.ZOHO_CREATOR_OWNER}/{settings.ZOHO_CREATOR_APP}/form/{settings.ZOHO_CREATOR_FORM}"
    async with httpx.AsyncClient(timeout=25) as c:
        r=await c.post(url,headers={"Authorization":f"Zoho-oauthtoken {token}"},json={"data":form_data})
        r.raise_for_status(); return r.json()
