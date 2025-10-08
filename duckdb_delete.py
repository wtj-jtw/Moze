import duckdb

from db_constant import db_name

# this module is used to delete old result before
# re-generating result after h3-cell resolution is adjusted.

conn = duckdb.connect(database=db_name)

conn.execute("""
drop table device_visits;
""")
# Verify table creation
print("Table dropped successfully:")
print(conn.execute("DESCRIBE device_visits").fetchdf())
conn.close()
