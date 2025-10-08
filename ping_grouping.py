import duckdb
import h3
import pandas as pd

import db_constant

# this is grouping algorithm. the input is table device_locations, and the output is duckdb table device_visits

con = duckdb.connect(db_constant.db_name)
df = con.execute("SELECT * FROM device_locations WHERE accuracy_m < 50 ORDER BY device_id, ts_utc").df()

# Add H3 cell
df["h3_cell"] = df.apply(lambda r: h3.latlng_to_cell(r.latitude, r.longitude, 12), axis=1)

# Group by device
visits = []
for device, group in df.groupby("device_id"):
    group = group.sort_values("ts_utc")
    current = [group.iloc[0]]
    for row in group.iloc[1:].itertuples():
        prev = current[-1]
        dt = (row.ts_utc - prev.ts_utc).total_seconds() / 60
        if row.h3_cell == prev.h3_cell and dt <= 10:
            current.append(row)
        else:
            start = current[0].ts_utc
            end = current[-1].ts_utc
            duration = (end - start).total_seconds() / 60
            h3_loc = current[0].h3_cell
            visits.append([device, start, end, h3_loc, duration])
            current = [row]
    # finalize last
    if current:
        start = current[0].ts_utc
        end = current[-1].ts_utc
        duration = (end - start).total_seconds() / 60
        h3_loc = current[0].h3_cell
        visits.append([device, start, end, h3_loc, duration])

visits_df = pd.DataFrame(visits, columns=["device_id", "start_time", "end_time", "h3_location", "duration_minutes"])
visits_df["visit_type"] = visits_df["duration_minutes"].apply(lambda d: "stay" if d >= 5 else "pass_by")

con.register("visits_df", visits_df)
con.execute("CREATE TABLE device_visits AS SELECT * FROM visits_df")
