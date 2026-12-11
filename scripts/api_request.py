import logging
import time

import requests

logger = logging.getLogger(__name__)


def fetch_data(url, retries=3, backoff=2, timeout=30):
    """Appelle l'API Open-Meteo avec nouvelles tentatives (backoff exponentiel)."""
    logger.info("Fetching data from Open-Meteo API")
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            logger.info("API request successful")
            return response.json()
        except requests.RequestException as e:
            logger.warning("Attempt %d/%d failed: %s", attempt, retries, e)
            if attempt == retries:
                raise
            time.sleep(backoff ** attempt)
