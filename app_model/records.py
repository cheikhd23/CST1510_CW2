import pandas as pd

TABLE = "records"


def load_csv(conn, csv_path):
    """Load the earthquake CSV into the records table."""
    df = pd.read_csv(csv_path)
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    return len(df)


def get_columns(conn):
    """Return the column names from the records table."""
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
    return [column[0] for column in cur.description]


def get_all_records(conn):
    """Read every record, including its SQLite row ID."""
    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {TABLE}",
        conn,
    )


def count_records(conn):
    """Count the records stored in the database."""
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
    return cur.fetchone()[0]


def _check_column(conn, column):
    """Only allow column names that exist in our table."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Find records containing the search text."""
    _check_column(conn, column)

    sql = (
        f"SELECT rowid AS row_id, * FROM {TABLE} "
        f"WHERE {column} LIKE ?"
    )

    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """Add a record using a dictionary of column names and values."""
    for column in values:
        _check_column(conn, column)

    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)

    cur = conn.cursor()
    cur.execute(
        f"INSERT INTO {TABLE} ({names}) VALUES ({marks})",
        tuple(values.values()),
    )
    conn.commit()


def update_record(conn, row_id, column, value):
    """Change one field in the selected record."""
    _check_column(conn, column)

    cur = conn.cursor()
    cur.execute(
        f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?",
        (value, row_id),
    )
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    """Delete the selected record."""
    cur = conn.cursor()
    cur.execute(
        f"DELETE FROM {TABLE} WHERE rowid = ?",
        (row_id,),
    )
    conn.commit()
    return cur.rowcount