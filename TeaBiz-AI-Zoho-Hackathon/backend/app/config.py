from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file=".env", extra="ignore")
    DATABASE_URL:str="sqlite:///./teabiz.db"
    JWT_SECRET:str="CHANGE_ME_32_CHAR_RANDOM_SECRET"
    JWT_EXPIRE_MINUTES:int=720
    ADMIN_USERNAME:str="admin"
    ADMIN_PASSWORD:str="CHANGE_ME"
    CORS_ORIGINS:str="http://localhost:8000"
    ZOHO_ACCOUNTS_URL:str="https://accounts.zoho.in"
    ZOHO_CLIENT_ID:str=""
    ZOHO_CLIENT_SECRET:str=""
    ZOHO_REFRESH_TOKEN:str=""
    ZOHO_API_DOMAIN:str="https://www.zohoapis.in"
    ZOHO_CREATOR_OWNER:str=""
    ZOHO_CREATOR_APP:str=""
    ZOHO_CREATOR_FORM:str="Sales"
    AI_BASE_URL:str=""
    AI_API_KEY:str=""
    AI_MODEL:str=""
settings=Settings()
