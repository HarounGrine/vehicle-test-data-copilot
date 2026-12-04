import pandas as pd

def check_vehicle_data(df: pd.DataFrame) -> None:
    """Check required vehicle signals, measurement types, and timestamps.

    Args:
        df: A pandas DataFrame containing the vehicle dataset.  
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError(f"df must be a pandas DataFrame, not {type(df).__name__}")
    if df.empty:
        raise ValueError("Vehicle data is empty.")

    required_columns = (
        "timestamp",
        "speed_kmh",
        "battery_voltage_v",
        "current_a",
    )
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    timestamp = df["timestamp"]
    if not pd.api.types.is_datetime64_any_dtype(timestamp.dtype):
        raise TypeError(
            "Column 'timestamp' must contain datetime values; "
            f"got {timestamp.dtype}"
        )

    measurement_columns = ("speed_kmh", "battery_voltage_v", "current_a")
    for column in measurement_columns:
        dtype = df[column].dtype
        if (
            not pd.api.types.is_numeric_dtype(dtype)
            or pd.api.types.is_bool_dtype(dtype)
        ):
            raise TypeError(
                f"Column '{column}' must contain numeric measurements; got {dtype}"
            )
        if df[column].isna().any():
            raise ValueError(f"Column '{column}' contains missing values.")

    if timestamp.isna().any():
            raise ValueError("Column 'timestamp' contains missing values.")
    if timestamp.duplicated().any():
            raise ValueError("Column 'timestamp' contains duplicate timestamps.")
    if not timestamp.is_monotonic_increasing:
            raise ValueError("Column 'timestamp' must be in ascending order.")