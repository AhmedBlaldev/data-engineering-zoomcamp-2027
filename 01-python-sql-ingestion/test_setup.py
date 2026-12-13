import duckdb
import pandas as pd

print("DuckDB version:", duckdb.__version__)
print(duckdb.sql("SELECT 'Environment Ready!' AS status").df())