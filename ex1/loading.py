import importlib.util
import importlib.metadata


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()
    print("Checking dependencies:")
    analyzing = True
    print()
    try:
        import pandas as pd
        pandas_package = importlib.util.find_spec('pandas')
        pandas_package_version = importlib.metadata.version('pandas')
        if pandas_package:
            print(
                f"[OK] {pandas_package.name} ({pandas_package_version})"
                " - Data manipulation ready")
    except ModuleNotFoundError as mnfe:
        print(f"[KO] {mnfe}")
        analyzing = False
    except StopIteration as si:
        print(si)
    except importlib.metadata.PackageNotFoundError as pnfe:
        print(pnfe)
    try:
        import numpy as np
        numpy_package = importlib.util.find_spec('numpy')
        numpy_package_version = importlib.metadata.version('numpy')
        if numpy_package:
            print(
                f"[OK] {numpy_package.name} ({numpy_package_version})"
                " - Numerical computation ready")
    except ModuleNotFoundError as mnfe:
        print(f"[KO] {mnfe}")
        analyzing = False
    except StopIteration as si:
        print(si)
    except importlib.metadata.PackageNotFoundError as pnfe:
        print(pnfe)
    try:
        import requests as rq
        requests_package = importlib.util.find_spec('requests')
        requests_package_version = importlib.metadata.version('requests')
        if requests_package:
            print(
                f"[OK] {requests_package.name} ({requests_package_version})"
                " - Network access ready")
    except ModuleNotFoundError as mnfe:
        print(f"[KO] {mnfe}")
        analyzing = False
    except StopIteration as si:
        print(si)
    except importlib.metadata.PackageNotFoundError as pnfe:
        print(pnfe)
    try:
        import matplotlib.pyplot as plot
        matplotlib_package = importlib.util.find_spec('matplotlib')
        matplotlib_package_version = importlib.metadata.version('matplotlib')
        if matplotlib_package:
            print(
                f"[OK] {matplotlib_package.name} ({matplotlib_package_version})"
                " - Visualization ready")
    except ModuleNotFoundError as mnfe:
        print(f"[KO] {mnfe}")
        analyzing = False
    except StopIteration as si:
        print(si)
    except importlib.metadata.PackageNotFoundError as pnfe:
        print(pnfe)
    print()
    if analyzing:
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
    else:
        print("You can install dependencies with pip or poetry.\n")
        print("For pip:")
        print("pip install -r requirements.txt")
        print("python3 loading.py\n")
        print("For poetry:")
        print("poetry install")
        print("poetry run python loading.py")


if __name__ == "__main__":
    main()
