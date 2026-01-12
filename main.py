import sys
from pathlib import Path

# Add src folder to the Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

# Now import fetch_data
from fetch_data import fetch_stock_data

if __name__ == "__main__":
    df = fetch_stock_data("AAPL", "2023-01-01", "2024-01-01")
    print(df.head())
