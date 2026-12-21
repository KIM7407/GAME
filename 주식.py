import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go

# ----------------------------------------------------
# 페이지 기본 설정
# ----------------------------------------------------
st.set_page_config(
    page_title="주가 조회 앱",
    page_icon="📈",
    layout="centered",
)

# ----------------------------------------------------
# 제목과 간단한 설명
# ----------------------------------------------------
st.title("📈 내 주식 조회 앱")
st.write(
    "종목 코드를 입력하면 최근 1년간의 주가 흐름을 그래프로 보여드려요. "
    "예시: 삼성전자는 `005930.KS`, 애플은 `AAPL` 처럼 입력하시면 됩니다."
)

# ----------------------------------------------------
# 종목 코드 입력창
# ----------------------------------------------------
ticker_input = st.text_input(
    "종목 코드를 입력하세요",
    value="AAPL",
    placeholder="예: 005930.KS (삼성전자), AAPL (애플)",
)

# 입력값 앞뒤 공백 제거 및 대문자로 변환 (코드 형식 통일을 위해)
ticker = ticker_input.strip().upper()

if ticker:
    # ----------------------------------------------------
    # yfinance로 최근 1년치 주가 데이터 가져오기
    # ----------------------------------------------------
    with st.spinner(f"{ticker} 데이터를 불러오는 중이에요..."):
        try:
            stock = yf.Ticker(ticker)
            # period="1y" -> 최근 1년 데이터를 요청
            history = stock.history(period="1y")
        except Exception as e:
            history = pd.DataFrame()  # 오류 발생 시 빈 데이터프레임으로 처리
            st.error(f"데이터를 불러오는 중 문제가 발생했어요: {e}")

    # 데이터가 비어있다면 잘못된 종목 코드일 가능성이 큼
    if history.empty:
        st.warning(
            "해당 종목의 데이터를 찾을 수 없어요. 종목 코드를 다시 확인해 주세요. "
            "(한국 주식은 뒤에 .KS 또는 .KQ를 붙여야 해요)"
        )
    else:
        # ----------------------------------------------------
        # 현재가와 1년 등락률 계산
        # ----------------------------------------------------
        first_close = history["Close"].iloc[0]   # 1년 전 종가
        last_close = history["Close"].iloc[-1]   # 가장 최근 종가
        change_rate = (last_close - first_close) / first_close * 100  # 등락률(%)

        # 통화 단위 추정: 한국 종목(.KS, .KQ)은 원, 그 외는 달러로 표시
        currency = "원" if ticker.endswith((".KS", ".KQ")) else "$"

        # ----------------------------------------------------
        # 지표 카드 2개를 나란히 표시 (현재가 / 1년 등락률)
        # ----------------------------------------------------
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="현재가",
                value=f"{last_close:,.0f} {currency}" if currency == "원" else f"{currency}{last_close:,.2f}",
            )

        with col2:
            st.metric(
                label="최근 1년 등락률",
                value=f"{change_rate:+.2f}%",
                delta=f"{change_rate:+.2f}%",  # 양수면 초록색 위쪽 화살표, 음수면 빨간색 아래쪽 화살표로 표시됨
            )

        # ----------------------------------------------------
        # Plotly 꺾은선 그래프로 주가 흐름 보여주기
        # ----------------------------------------------------
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=history.index,
                y=history["Close"],
                mode="lines",
                name="종가",
                line=dict(width=2),
            )
        )
        fig.update_layout(
            title=f"{ticker} 최근 1년 주가 추이",
            xaxis_title="날짜",
            yaxis_title=f"종가 ({currency})",
            hovermode="x unified",  # 마우스를 올리면 해당 날짜의 값을 보여줌
            margin=dict(l=20, r=20, t=50, b=20),
        )

        st.plotly_chart(fig, use_container_width=True)

        # ----------------------------------------------------
        # 참고용 원본 데이터 표 (접었다 펼 수 있게)
        # ----------------------------------------------------
        with st.expander("원본 데이터 보기"):
            st.dataframe(history[["Open", "High", "Low", "Close", "Volume"]])

else:
    st.info("종목 코드를 입력하면 그래프가 여기에 나타나요.")
