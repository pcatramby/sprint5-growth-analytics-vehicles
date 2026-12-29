from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from app import calc_kpis, load_data

ROOT = Path(__file__).resolve().parents[1]


def test_dataset_quality():
    df = load_data(ROOT / "vehicles_us.csv")
    assert len(df) == 240
    assert df["listing_id"].is_unique
    assert (df["leads"] <= df["clicks"]).all()
    assert (df["clicks"] <= df["impressions"]).all()
    assert (df[["price", "odometer", "spend_eur"]] >= 0).all().all()


def test_kpi_ratio_of_totals_and_zero():
    df = pd.DataFrame({"clicks":[5, 15], "leads":[1, 3], "impressions":[100, 300], "spend_eur":[11., 29.]})
    assert calc_kpis(df) == {"leads":4, "spend":40., "ctr":.05, "conversion":.2, "cpl":10.}
    assert calc_kpis(df.iloc[:0])["cpl"] is None


def test_render_and_filter():
    at = AppTest.from_file(ROOT / "app.py", default_timeout=20).run()
    assert not at.exception
    assert len(at.header) >= 1
    assert len(at.get("plotly_chart")) == 2
    at.checkbox[0].uncheck().run()
    assert not at.exception
    assert len(at.get("plotly_chart")) == 1
    at.checkbox[1].uncheck().run()
    assert not at.exception
    assert len(at.get("plotly_chart")) == 0
    at.multiselect[0].set_value([]).run()
    assert not at.exception
    assert any("Não há anúncios" in x.value for x in at.info)
