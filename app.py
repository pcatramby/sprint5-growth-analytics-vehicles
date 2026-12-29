"""Protótipo didático de dashboard de veículos e aquisição de leads."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path(__file__).resolve().parent / "vehicles_us.csv"
REQUIRED = {"listing_id", "model_year", "vehicle_type", "odometer", "price",
            "channel", "impressions", "clicks", "leads", "spend_eur"}


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    """Carrega a base e verifica o esquema antes de alimentar o dashboard."""
    data = pd.read_csv(path)
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError("Colunas ausentes: " + ", ".join(sorted(missing)))
    if data["listing_id"].duplicated().any():
        raise ValueError("Há identificadores de anúncios duplicados.")
    return data


def calc_kpis(data: pd.DataFrame) -> dict:
    """Calcula métricas pela soma dos numeradores e denominadores."""
    clicks = int(data["clicks"].sum())
    leads = int(data["leads"].sum())
    impressions = int(data["impressions"].sum())
    spend = float(data["spend_eur"].sum())
    return {
        "leads": leads,
        "spend": spend,
        "ctr": clicks / impressions if impressions else None,
        "conversion": leads / clicks if clicks else None,
        "cpl": spend / leads if leads else None,
    }


def fmt_percent(value):
    return "—" if value is None else f"{value:.2%}"


def fmt_eur(value):
    return "—" if value is None else f"€ {value:,.2f}"


def main():
    st.set_page_config(page_title="Radar de anúncios | Growth Analytics", page_icon="📊", layout="wide")
    st.header("Radar de anúncios de veículos")
    st.caption("Estudo de Growth Analytics · Portugal · Dados 100% sintéticos, sem clientes reais.")
    try:
        data = load_data(DATA_PATH)
    except (OSError, ValueError) as error:
        st.error(f"Não foi possível carregar a base. {error}")
        st.stop()

    st.sidebar.header("Filtros de análise")
    channels = sorted(data["channel"].unique())
    types = sorted(data["vehicle_type"].unique())
    chosen_channels = st.sidebar.multiselect("Canais", channels, default=channels)
    chosen_types = st.sidebar.multiselect("Tipos de veículo", types, default=types)
    current = data[
        data["channel"].isin(chosen_channels) & data["vehicle_type"].isin(chosen_types)
    ].copy()

    if current.empty:
        st.info("Não há anúncios para os filtros escolhidos. Selecione ao menos um canal e um tipo.")
        return

    kpis = calc_kpis(current)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Anúncios", len(current))
    c2.metric("Leads", kpis["leads"])
    c3.metric("Conversão clique → lead", fmt_percent(kpis["conversion"]))
    c4.metric("CPL", fmt_eur(kpis["cpl"]))
    st.caption(f"Investimento simulado: {fmt_eur(kpis['spend'])} · CTR: {fmt_percent(kpis['ctr'])}")

    st.subheader("Exploração de preço e quilometragem")
    st.write("Selecione os gráficos que deseja examinar. Os filtros afetam toda a análise.")
    histogram = st.checkbox("Exibir histograma", value=True)
    scatter = st.checkbox("Exibir gráfico de dispersão", value=True)

    if histogram:
        # A distribuição ajuda a identificar concentração e valores extremos.
        fig = px.histogram(current, x="price", nbins=20, color="vehicle_type",
                           labels={"price": "Preço (€)", "vehicle_type": "Tipo"},
                           title="Distribuição dos preços dos anúncios")
        fig.update_layout(barmode="stack", yaxis_title="Quantidade de anúncios")
        st.plotly_chart(fig, use_container_width=True, key="histogram")

    if scatter:
        # Uma associação entre quilometragem e preço não demonstra causalidade.
        fig = px.scatter(current, x="odometer", y="price", color="vehicle_type",
                         hover_data=["model_year", "channel", "listing_id"],
                         labels={"odometer": "Quilometragem (km)", "price": "Preço (€)",
                                 "vehicle_type": "Tipo"},
                         title="Quilometragem × preço")
        st.plotly_chart(fig, use_container_width=True, key="scatter")

    st.subheader("Comparação de aquisição por canal")
    summary = current.groupby("channel", as_index=False).agg(
        anuncios=("listing_id", "count"), cliques=("clicks", "sum"),
        leads=("leads", "sum"), gasto_eur=("spend_eur", "sum")
    )
    summary["cpl_eur"] = summary["gasto_eur"].div(summary["leads"].replace(0, float("nan")))
    summary["conversao_pct"] = 100 * summary["leads"].div(summary["cliques"].replace(0, float("nan")))
    st.dataframe(summary.round(2), hide_index=True, use_container_width=True)
    st.info("CPL é custo por lead, não por venda. Os dados são simulados e não medem causalidade nem rentabilidade real.")
    with st.expander("Ver dados filtrados"):
        st.dataframe(current, hide_index=True, use_container_width=True)
    st.caption("Exemplo didático preparado com assistência de IA. Revisão e validação pessoal do estudante pendentes.")


if __name__ == "__main__":
    main()
