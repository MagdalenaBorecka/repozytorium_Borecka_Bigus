import pandas as pd

from src.io_plot import wczytaj_dane, rysuj_wykres


def test_wczytanie_csv(tmp_path):
    plik = tmp_path / "dane.csv"

    plik.write_text(
        "czas (s),HR (bpm)\n0,60\n1,90\n2,120\n"
    )

    df = wczytaj_dane(plik)

    assert len(df) == 3
    assert df["HR (bpm)"].tolist() == [60, 90, 120]


def test_czyszczenie_danych(tmp_path):
    plik = tmp_path / "dane.csv"

    plik.write_text(
        "czas (s),HR (bpm)\n0,0\n1,70\n2,250\n3,\n"
    )

    df = wczytaj_dane(plik)

    assert len(df) == 1
    assert df["HR (bpm)"].tolist() == [70]


def test_powtorzony_czas(tmp_path):
    plik = tmp_path / "dane.csv"

    plik.write_text(
        "czas (s),HR (bpm)\n0,70\n0,80\n1,90\n"
    )

    df = wczytaj_dane(plik)

    assert df["HR (bpm)"].tolist() == [70, 90]


def test_pusty_csv(tmp_path):
    plik = tmp_path / "pusty.csv"
    plik.write_text("czas (s),HR (bpm)\n")

    df = wczytaj_dane(plik)

    assert df.empty


def test_zapis_wykresu(tmp_path):
    df = pd.DataFrame({
        "czas (s)": [0, 1, 2],
        "HR (bpm)": [60, 90, 120]
    })

    plik = tmp_path / "wykres.png"

    wynik = rysuj_wykres(df, str(plik))

    assert plik.exists()
    assert plik.stat().st_size > 0
    assert wynik == str(plik)