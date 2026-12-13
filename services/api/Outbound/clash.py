
import os

import aiohttp

GROWLINK_INTERNAL_API_URL = (
    "http://growlink-api:8766/internal/clash/display"
)

INTERNAL_API_TOKEN = os.getenv(
    "INTERNAL_API_TOKEN",
    "",
).strip()

API_TIMEOUT = aiohttp.ClientTimeout(total=20)


async def display_clash(
    action: str,
    guild_id: int,
    channel_id: int,
    user_id: int,
):
    if not GROWLINK_INTERNAL_API_URL:
        raise RuntimeError("GrowLink internal API URL is not configured.")

    if not INTERNAL_API_TOKEN:
        raise RuntimeError("Internal API token is not configured.")

    payload = {
        "action": action,
        "guild_id": guild_id,
        "channel_id": channel_id,
        "user_id": user_id,
    }

    headers = {
        "Authorization": f"Bearer {INTERNAL_API_TOKEN}",
    }

    async with aiohttp.ClientSession(
        timeout=API_TIMEOUT,
        headers=headers,
    ) as session:
        async with session.post(
            GROWLINK_INTERNAL_API_URL,
            json=payload,
        ) as response:
            if response.status != 200:
                try:
                    result = await response.json()
                    detail = result.get("detail", "Unknown API error.")
                except (ValueError, aiohttp.ContentTypeError):
                    detail = "Unknown API error."

                raise RuntimeError(
                    f"GrowLink API returned {response.status}: {detail}"
                )

            result = await response.json()

            if not result.get("success"):
                raise RuntimeError("GrowLink failed to display Clash view.")

            return result
