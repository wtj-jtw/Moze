import duckdb

from db_constant import db_name

# this module is used to do ad-hoc query from device_locations to see loaded original data,
# and from device_visits to check stay/pass-by status for a device

conn = duckdb.connect(database=db_name)
# print(conn.execute("select distinct device_id from device_locations limit 5").fetchdf())
# print(conn.execute("select * from device_locations where device_id = 'be671246-51bb-479c-9364-e76a57b578f3'").fetchdf().to_string())
# print(conn.execute("select device_id,ts_utc,latitude,longitude,accuracy_m from device_locations where device_id in ( '78805d50-5ebb-4772-a634-0301b479f300','42f6cb96-8133-4ca2-a1c3-fc52d719e0f5','c82a81c4-42db-44e5-a530-791ce3d6c6eb')").fetchdf().to_string())
print(conn.execute("select *  from device_visits where device_id in ( '78805d50-5ebb-4772-a634-0301b479f300','42f6cb96-8133-4ca2-a1c3-fc52d719e0f5','c82a81c4-42db-44e5-a530-791ce3d6c6eb')").fetchdf().to_string())
conn.close()

# """
#                              device_id
# 0  be671246-51bb-479c-9364-e76a57b578f3
# 1  dd4f9e01-8cf7-498e-a007-8f80764b7739
# 2  6c31eaaa-658f-4522-830f-d5ce7e5b445f
# 3  e895397b-cae0-4a31-a569-f3273d298b8c
# 4  74d2e254-60ff-4282-af5c-50dde602515f
# """