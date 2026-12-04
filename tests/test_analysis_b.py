import math
import pandas as pd

from src.analysis import maks_hr, srednie_hr


def test_srednie_i_maks_hr_typowe_wartosci():
    """Sprawdza srednia (90.0) i maksimum (120.0) dla danych [60, 90, 120]."""
    df = pd.DataFrame({
        "czas (s)": [0.0, 1.0, 2.0],
        "HR (bpm)": [60, 90, 120],
    })

    assert srednie_hr(df) == 90.0
    assert maks_hr(df) == 120.0


def test_pusta_ramka_z_prawidlowymi_kolumnami():
    """Przypadek brzegowy: pusta ramka zwraca NaN dla sredniej i maksimum."""
    df = pd.DataFrame(columns=["czas (s)", "HR (bpm)"])

    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))


def test_kolumna_hr_tylko_braki_nan():
    """Przypadek brzegowy: brakujace wartosci HR sa pomijane i daja NaN."""
    df = pd.DataFrame({
        "czas (s)": [0.0, 1.0, 2.0],
        "HR (bpm)": [float("nan"), None, float("nan")],
    })

    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))