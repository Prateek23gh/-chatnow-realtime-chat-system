from app.db.redis import redis_client


MESSAGE_LIMIT = 5

TIME_WINDOW = 10


async def is_rate_limited(
    user_email: str
):

    key = f"rate_limit:{user_email}"

    current_count = await redis_client.incr(
        key
    )

    if current_count == 1:

        await redis_client.expire(
            key,
            TIME_WINDOW
        )

    return current_count > MESSAGE_LIMIT