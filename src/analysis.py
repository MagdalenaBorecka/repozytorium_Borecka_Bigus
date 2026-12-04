"""
Analiza danych - OSOBA B.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import math
import pandas as pd


def _wybierz_kolumne_hr(df):
    """Zwraca nazwe kolumny z tetnem lub None, jesli brak odpowiedniej kolumny."""
    if not isinstance(df, pd.DataFrame) or df.empty:
        return None
    if "HR (bpm)" in df.columns:
        return "HR (bpm)"
    if "HR  (bpm)" in df.columns:
        return "HR  (bpm)"
    return None


def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: srednie tetno w bpm.
    """
    kolumna = _wybierz_kolumne_hr(df)
    if kolumna is None:
        return math.nan

    wartosci = pd.to_numeric(df[kolumna], errors="coerce").dropna()
    if wartosci.empty:
        return math.nan

    return float(wartosci.mean())


def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: maksymalne tetno w bpm.
    """
    kolumna = _wybierz_kolumne_hr(df)
    if kolumna is None:
        return math.nan

    wartosci = pd.to_numeric(df[kolumna], errors="coerce").dropna()
    if wartosci.empty:
        return math.nan

    return float(wartosci.max())