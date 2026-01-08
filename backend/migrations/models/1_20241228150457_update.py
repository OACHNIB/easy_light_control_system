from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `lightsensordata` MODIFY COLUMN `timestamp` DATETIME(6) NOT NULL;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `lightsensordata` MODIFY COLUMN `timestamp` DATETIME(6) NOT NULL  DEFAULT CURRENT_TIMESTAMP(6);"""
