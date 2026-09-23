import sys
import importlib.util
import importlib.metadata
import numpy as np
import matplotlib.pyplot as plot
import pandas as pd


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()
    print("Checking dependencies:")
    pandas_package = importlib.util.find_spec('pandas')
    pandas_package_version = importlib.metadata.version('pandas')
    if pandas_package:
        print(
            f"[OK] {pandas_package.name} ({pandas_package_version})"
            " - Data manipulation ready")
    numpy_package = importlib.util.find_spec('numpy')
    numpy_package_version = importlib.metadata.version('numpy')
    if numpy_package:
        print(
            f"[OK] {numpy_package.name} ({numpy_package_version})"
            " - Numerical computation ready")
    requests_package = importlib.util.find_spec('requests')
    requests_package_version = importlib.metadata.version('requests')
    if requests_package:
        print(
            f"[OK] {requests_package.name} ({requests_package_version})"
            " - Network acess ready")
    matplotlib_package = importlib.util.find_spec('matplotlib')
    matplotlib_package_version = importlib.metadata.version('matplotlib')
    if matplotlib_package:
        print(
            f"[OK] {matplotlib_package.name} ({matplotlib_package_version})"
            " - Visualization ready")
    print()
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    data = np.random.random(1000)
    data_series = pd.Series(data)
    mean = data_series.rolling(window=50).mean()
    plot.plot(data)
    plot.plot(data_series)
    plot.plot(mean)
    plot.savefig("matrix_analysis.png")
    print("Generating visualization...")
    print()
    print("Analysis complete!\nResults saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
