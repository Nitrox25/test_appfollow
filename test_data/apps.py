from dataclasses import dataclass


@dataclass(frozen=True)
class StoreApp:
    name: str
    store_id: str
    store_url: str


TELEGRAM = StoreApp(
    name="Telegram",
    store_id="org.telegram.messenger",
    store_url="https://play.google.com/store/apps/details?id=org.telegram.messenger",
)
