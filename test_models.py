
from app.db.base import Base
import app.models

for table_name, table in Base.metadata.tables.items():

    print(f"\nTable: {table_name}")

    for column in table.columns:
        print(
            f"Column: {column.name}, "
            f"Type: {column.type}, "
            f"Primary Key: {column.primary_key}"
        )

        for foreign_key in column.foreign_keys:
            print(
                f"  Foreign Key: "
                f"{foreign_key.target_fullname}"
            )
