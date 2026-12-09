import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SHOP_")
    debug: bool = False
    port: int = 8000
    allowed_hosts: list[str] = ["localhost"]


print(Settings())  # defaults

os.environ["SHOP_PORT"] = "9000"  # in real life these come from the shell or the host
os.environ["SHOP_DEBUG"] = "true"
os.environ["SHOP_ALLOWED_HOSTS"] = '["shop.example.com", "localhost"]'
s = Settings()
print(s.port, type(s.port).__name__, s.debug, s.allowed_hosts)
