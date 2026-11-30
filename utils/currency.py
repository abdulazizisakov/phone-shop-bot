import requests

from config import settings


def convert_to_usd(amount: float) -> float:
    rate_uzs_in_usd = float(requests.get(settings.CBU_USD_URL).json()[0]["Rate"])

    return round(amount / rate_uzs_in_usd, 2)
