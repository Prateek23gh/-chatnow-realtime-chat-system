from app.db.redis import redis_client


ONLINE_USERS_KEY = "online_users"


async def set_user_online(
    user_email: str
):

    await redis_client.hincrby(
        ONLINE_USERS_KEY,
        user_email,
        1
    )


async def set_user_offline(
    user_email: str
):

    count = await redis_client.hincrby(
        ONLINE_USERS_KEY,
        user_email,
        -1
    )

    if count <= 0:

        await redis_client.hdel(
            ONLINE_USERS_KEY,
            user_email
        )


async def get_online_users():

    users = await redis_client.hkeys(
        ONLINE_USERS_KEY
    )

    return users