
import os
import aiohttp

ETICKET_API_URL = os.getenv("ETICKET_API_URL")


async def check_connection():
    if not ETICKET_API_URL:
        return {
            "success": False,
            "message": "Rasmiy API manzili hali sozlanmagan."
        }

    timeout = aiohttp.ClientTimeout(total=15)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(ETICKET_API_URL) as response:
                return {
                    "success": response.status == 200,
                    "message": f"API javobi: {response.status}"
                }
    except aiohttp.ClientError:
        return {
            "success": False,
            "message": "API bilan ulanish amalga oshmadi."
        }
