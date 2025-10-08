1. run uv sync
2. move raw csv to root folder
3. run duckdb_write.py, this will create a local database gps_ping_data.duckdb and a table device_locations in it
4. run ping_grouping.py, this is where the algorithm is. it will generate device_visits table in the local data base

device_locations
                              device_id              ts_utc  latitude  longitude  accuracy_m
0  be671246-51bb-479c-9364-e76a57b578f3 2025-09-02 00:33:41  37.29884  -83.18264        18.0
1  be671246-51bb-479c-9364-e76a57b578f3 2025-09-02 07:51:15  37.33168  -82.97834        35.0
2  be671246-51bb-479c-9364-e76a57b578f3 2025-09-02 09:26:22  37.29881  -83.18269        24.0
3  be671246-51bb-479c-9364-e76a57b578f3 2025-09-02 09:26:28  37.29884  -83.18263        19.0
4  be671246-51bb-479c-9364-e76a57b578f3 2025-09-03 22:36:52  37.29884  -83.18261        27.0
5  be671246-51bb-479c-9364-e76a57b578f3 2025-09-03 22:38:52  37.29880  -83.18260        10.0
6  be671246-51bb-479c-9364-e76a57b578f3 2025-09-04 07:54:46  37.29880  -83.18260        12.0
7  be671246-51bb-479c-9364-e76a57b578f3 2025-09-04 07:54:46  37.29883  -83.18262        25.0

device_visits (h3 resolution is 12, its edge is 9.257m, similar to the size of a shop)
                              device_id          start_time            end_time      h3_location  duration_minutes visit_type
0  42f6cb96-8133-4ca2-a1c3-fc52d719e0f5 2025-09-01 16:36:20 2025-09-01 16:48:46  8c2a843621631ff         12.433333       stay
1  78805d50-5ebb-4772-a634-0301b479f300 2025-09-02 05:16:22 2025-09-02 05:16:22  8c446dda58745ff          0.000000    pass_by
2  78805d50-5ebb-4772-a634-0301b479f300 2025-09-02 12:05:15 2025-09-02 12:05:15  8c2a141486347ff          0.000000    pass_by
3  78805d50-5ebb-4772-a634-0301b479f300 2025-09-03 07:18:57 2025-09-03 07:18:57  8c264d6085259ff          0.000000    pass_by
4  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 02:31:36 2025-09-03 02:31:36  8c26cbd8ac8b5ff          0.000000    pass_by
5  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 02:31:44 2025-09-03 02:31:44  8c26cbd8ac8e1ff          0.000000    pass_by
6  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 02:32:16 2025-09-03 02:32:16  8c26cbd8ac889ff          0.000000    pass_by
7  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 08:22:50 2025-09-03 08:22:50  8c26cbd9d8915ff          0.000000    pass_by
8  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 12:02:48 2025-09-03 12:02:48  8c26cbd9d89c1ff          0.000000    pass_by
9  c82a81c4-42db-44e5-a530-791ce3d6c6eb 2025-09-03 12:03:42 2025-09-03 12:03:42  8c26cbd9d89e9ff          0.000000    pass_by

5. i tried to put a fastapi app inside this project to provide api, 
but there are some issues, so i delete it. you can do ad-hoc queries in duckdb_read.py.
6. the whole flow is manual currently, they can be chained to provide ETL for 1 single csv file.
7. for a production level usage. Airflow is needed to do scheduler when there are multiple files. 
duckdb should be replaced with Oracle/MySql. ETL process should be put between Oracle/Mysqls(OLTP) and a 
data warehouse(OLAP) which provide read-only access so that api can query them quickly without affecting OLTPs 