import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="MBTI로 포켓몬 찾기", layout="wide")

html_code = """
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MBTI로 포켓몬 찾기</title>
  <style>
    :root {
      --cream: #fff9e9;
      --cream-deep: #fff1c8;
      --yellow: #ffd85a;
      --yellow-deep: #f4b93f;
      --brown: #5d4228;
      --muted: #896d4b;
      --white: #fffdf7;
      --shadow: 0 16px 40px rgba(130, 91, 27, 0.14);
    }
    * { box-sizing: border-box; }
    /* ... 나머지 style, body, script 코드는 동일 ... */
  </style>
</head>
<body>
  <!-- 기존 HTML 본문 전체 붙여넣기 -->
</body>
</html>
"""

components.html(html_code, height=950, scrolling=True)
