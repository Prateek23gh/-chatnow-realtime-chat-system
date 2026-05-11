from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    MONGO_URL = os.getenv("MONGO_URL")

    DATABASE_NAME = os.getenv("DATABASE_NAME")

    SECRET_KEY = os.getenv("SECRET_KEY")

    ALGORITHM = os.getenv("ALGORITHM")
    


    REDIS_URL = os.getenv("REDIS_URL")

    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    )


settings = Settings()

