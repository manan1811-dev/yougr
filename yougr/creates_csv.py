import json
import pandas as pd
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="yougr"
    )

def expand_sizes(sizes_val):
    """Convert sizes JSON to list of dicts with size and status."""
    try:
        sizes = json.loads(sizes_val) if isinstance(sizes_val, str) else sizes_val
        result = []
        for size in sizes.get("In-Stock", []):
            result.append({"size": size, "status": "in stock"})
        for size in sizes.get("Out-Of-Stock", []):
            result.append({"size": size, "status": "out stock"})
        return result
    except:
        return []

def export_to_csv():
    conn = get_connection()
    query = "SELECT * FROM products"
    df = pd.read_sql(query, conn)
    conn.close()

    json_columns = ["images", "color_variants", "details", "description", "features"]

    for col in json_columns:
        if col in df.columns:
            df[col] = df[col].apply(
                lambda x: json.dumps(x) if isinstance(x, (dict, list)) else x
            )

    # Expand sizes into multiple rows
    rows = []
    for _, row in df.iterrows():
        size_list = expand_sizes(row.get("sizes", "{}"))
        if size_list:
            for s in size_list:
                new_row = row.drop(labels=["sizes","id"]).to_dict()
                new_row["size"] = s["size"]
                new_row["size_status"] = s["status"]
                rows.append(new_row)
        else:
            new_row = row.drop(labels=["sizes"]).to_dict()
            new_row["size"] = "N/A"
            new_row["size_status"] = "N/A"
            rows.append(new_row)

    final_df = pd.DataFrame(rows)

    output_file = "new_10062026_v2.csv"
    final_df.to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"CSV created successfully: {output_file}")

if __name__ == "__main__":
    export_to_csv()