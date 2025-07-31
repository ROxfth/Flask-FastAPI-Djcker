"""
Add column to product
Он пригодится тем, кто не использует ORM, а пишет запросы БД вручную или при помощи сервисов.
"""

from yoyo import step

__depends__ = {}

steps = [
    step("ALTER TABLE products ADD COLUMN color varchar(100)", "ALTER TABLE products DROP COLUMN color")
]
