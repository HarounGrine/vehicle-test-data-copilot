

import pandas as pd
from pathlib import Path


def load_vehicle_data(source: str | Path | pd.DataFrame) -> pd.DataFrame:
    """Load the vehicle dataset from a file path or an existing DataFrame.

    Args:
        source: A file path (str or Path) pointing to the dataset, or a pandas DataFrame.

    Returns:
        A DataFrame containing the loaded vehicle dataset.
    """
    if isinstance(source, pd.DataFrame):
        return source
    if not isinstance(source, (str, Path)):
        raise TypeError(
            f"source must be a str, Path, or pandas DataFrame, "
            f"not {type(source).__name__}"
        )

    source_path = Path(source)
    if not source_path.exists():
        raise FileNotFoundError(f"Vehicle data file does not exist: {source_path}")
    if not source_path.is_file():
        raise ValueError(f"Vehicle data path is not a file: {source_path}")

    return pd.read_csv(source_path)

