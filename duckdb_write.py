import duckdb
import pandas as pd

from db_constant import db_name, csv_file_name

# this module includes process of
# 1.creating table in duckdb before ingesting csv data into it
# 2.loading csv to the  device_locations

def load_csv_to_device_locations(csv_path: str):
    """
    Load a CSV file where ts_utc is in epoch seconds,
    convert it to a UTC timestamp, filter invalid rows, and insert into device_locations.
    csv:

    """
    conn = duckdb.connect(database=db_name)
    # Step 1: Read the CSV as a DuckDB relation
    rel = conn.read_csv(csv_path, header=True)

    # Step 2: Transform ts_utc from epoch seconds → timestamp,
    # and filter invalid latitude/longitude / nulls
    filtered_rel = conn.execute(f"""
        SELECT 
            device_id,
            (TIMESTAMP '1970-01-01' + CAST(ts_utc AS DOUBLE) * INTERVAL '1 second') AS ts_utc,
            latitude,
            longitude,
            accuracy_m
        FROM rel
        WHERE 
            device_id IS NOT NULL AND
            ts_utc IS NOT NULL AND
            latitude IS NOT NULL AND
            longitude IS NOT NULL AND
            latitude BETWEEN -90 AND 90 AND
            longitude BETWEEN -180 AND 180
    """).fetch_arrow_table()

    # Step 3: Insert filtered data into the table
    conn.register("filtered_data", filtered_rel)
    conn.execute("INSERT INTO device_locations SELECT * FROM filtered_data")
    conn.unregister("filtered_data")
    conn.close()

    print(f"✅ Loaded {filtered_rel.num_rows} valid records into device_locations.")

def create_table():
    # Connect to an in-memory DuckDB database (or replace with a file name for persistence)
    conn = duckdb.connect(database=db_name)

    # Create table with the specified schema
    conn.execute("""
    CREATE TABLE device_locations (
        device_id   VARCHAR NOT NULL,
        ts_utc      TIMESTAMP NOT NULL,
        latitude    DOUBLE NOT NULL CHECK (latitude BETWEEN -90 AND 90),
        longitude   DOUBLE NOT NULL CHECK (longitude BETWEEN -180 AND 180),
        accuracy_m  DOUBLE
    );
    """)

    # Verify table creation
    print("Table created successfully:")
    conn.close()

# --- Example usage ---
if __name__ == "__main__":
    create_table()
    conn = duckdb.connect(database=db_name)
    # conn.execute("""
    # CREATE TABLE device_locations (
    #     device_id   VARCHAR NOT NULL,
    #     ts_utc      TIMESTAMP NOT NULL,
    #     latitude    DOUBLE NOT NULL CHECK (latitude BETWEEN -90 AND 90),
    #     longitude   DOUBLE NOT NULL CHECK (longitude BETWEEN -180 AND 180),
    #     accuracy_m  DOUBLE
    # );
    # """)

    # Example CSV load
    load_csv_to_device_locations(csv_file_name)
    # conn.close()
    # Verify results
    # print(conn.execute("SELECT * FROM device_locations LIMIT 5").fetchdf())

# Table created successfully:
# ✅ Loaded 1794592 valid records into device_locations.