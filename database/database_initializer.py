from psycopg import Connection

class DatabaseInitializer:

    def initialize(self) -> None:
        pass
#     بررسی و ایجاد دیتابیس در صورت نیاز.
# برقراری اتصال به دیتابیس پروژه.
# اگر دیتابیس تازه ساخته شده بود، ایجاد جدول‌ها.
# بستن اتصال در پایان کار.
  
    def create_database_if_not_exists(self) -> bool:
        pass  

    def connect(self)-> Connection:
        pass

    def create_tables(self, connection: Connection) -> None:
        pass