import csv

def count_rows_in_csv(file_path):
    """
    Counts the number of rows in a CSV file.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        int: The total number of rows in the file.
    """
    row_count = 0
    try:
        with open(file_path, mode='r', encoding='utf-8') as file:
            # Use csv.reader to process the file
            reader = csv.reader(file)
            for _ in reader:
                row_count += 1
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
    except Exception as e:
        print(f"An error occurred: {e}")
    return row_count

# Example usage:
if __name__ == "__main__":
    # Replace 'your_file.csv' with the path to your CSV file
    file_path = 'raw_pings.csv'
    total_rows = count_rows_in_csv(file_path)
    print(f"The total number of rows in the file is: {total_rows}")
    # 1794593












