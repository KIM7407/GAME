import streamlit as st

st.set_page_config(page_title="MBTI로 포켓몬 찾기", layout="wide")

html_code = """<!DOCTYPE html>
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

    body {
      margin: 0;
      min-height: 100vh;
      color: var(--brown);
      font-family: "Pretendard", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
      background:
        radial-gradient(circle at 10% 12%, rgba(255,255,255,.8) 0 5%, transparent 5.5%),
        radial-gradient(circle at 88% 18%, rgba(255,255,255,.75) 0 4%, transparent 4.5%),
        linear-gradient(145deg, #fffdf4 0%, var(--cream) 48%, #fff1bd 100%);
    }

    button { font: inherit; }

    .app {
      width: min(1100px, calc(100% - 32px));
      margin: 0 auto;
      padding: 42px 0 56px;
    }

    header { text-align: center; margin-bottom: 30px; }

    .eyebrow {
      display: inline-block;
      padding: 8px 15px;
      border-radius: 999px;
      color: #805b1d;
      background: #fff0b8;
      font-size: 0.92rem;
      font-weight: 800;
      letter-spacing: .03em;
    }

    h1 {
      margin: 15px 0 9px;
      font-size: clamp(2.2rem, 6vw, 4.3rem);
      line-height: 1.05;
      letter-spacing: -0.07em;
    }

    .subtitle {
      margin: 0 auto;
      color: var(--muted);
      font-size: clamp(1rem, 2.3vw, 1.25rem);
      font-weight: 600;
    }

    .panel {
      background: rgba(255, 253, 247, .9);
      border: 2px solid rgba(255, 216, 90, .52);
      border-radius: 30px;
      box-shadow: var(--shadow);
      padding: clamp(22px, 4vw, 42px);
    }

    .question-title {
      margin: 0 0 8px;
      font-size: clamp(1.4rem, 3vw, 2rem);
      letter-spacing: -0.04em;
    }

    .question-help { margin: 0 0 22px; color: var(--muted); font-size: 1.05rem; }

    .mbti-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    .mbti-button {
      min-height: 64px;
      border: 2px solid #f7df9b;
      border-radius: 17px;
      color: var(--brown);
      background: #fffaf0;
      cursor: pointer;
      font-size: 1.2rem;
      font-weight: 900;
      transition: transform .18s ease, background .18s ease, border-color .18s ease, box-shadow .18s ease;
    }

    .mbti-button:hover, .mbti-button:focus-visible {
      transform: translateY(-3px);
      border-color: var(--yellow-deep);
      background: #fff2bf;
      box-shadow: 0 8px 18px rgba(244, 185, 63, .2);
      outline: none;
    }

    .mbti-button.selected {
      border-color: #d99520;
      background: var(--yellow);
      box-shadow: 0 8px 18px rgba(211, 145, 24, .22);
    }

    .result {
      display: none;
      margin-top: 28px;
      overflow: hidden;
      animation: appear .45s ease both;
    }

    .result.show { display: block; }

    @keyframes appear {
      from { opacity: 0; transform: translateY(12px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .result-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      margin-bottom: 25px;
    }

    .type-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 14px;
      border-radius: 999px;
      color: #694714;
      background: #ffedaf;
      font-weight: 900;
    }

    .result h2 {
      margin: 13px 0 0;
      font-size: clamp(2rem, 5vw, 3.6rem);
      letter-spacing: -0.06em;
    }

    .result-layout {
      display: grid;
      grid-template-columns: minmax(190px, .8fr) 1.2fr;
      gap: 28px;
      align-items: stretch;
    }

    .pokemon-card {
      display: grid;
      place-items: center;
      min-height: 290px;
      border-radius: 25px;
      background: linear-gradient(145deg, #ffe889, #ffc94d);
      border: 3px solid rgba(255,255,255,.75);
      box-shadow: inset 0 -12px 0 rgba(203, 142, 31, .1);
    }

    .pokemon-emoji {
      font-size: clamp(7rem, 18vw, 11rem);
      line-height: 1;
      filter: drop-shadow(0 13px 5px rgba(122, 77, 12, .16));
      animation: float 3s ease-in-out infinite;
    }

    @keyframes float { 50% { transform: translateY(-8px) rotate(2deg); } }

    .reason-box {
      display: flex;
      flex-direction: column;
      justify-content: center;
      padding: 27px;
      border-radius: 25px;
      background: #fff9e8;
      border: 2px solid #f4e2ae;
    }

    .reason-box h3 { margin: 0 0 14px; font-size: 1.35rem; }
    .reason-box p { margin: 0; font-size: clamp(1.05rem, 2.2vw, 1.25rem); line-height: 1.8; font-weight: 600; }

    .compatibility {
      display: flex;
      align-items: center;
      gap: 14px;
      margin-top: 23px;
      padding: 18px 21px;
      border-radius: 18px;
      background: #fff0bd;
      font-size: 1.1rem;
      font-weight: 800;
    }

    .compatibility strong { color: #a66b0b; font-size: 1.35rem; }

    .reset {
      display: block;
      margin: 23px auto 0;
      padding: 13px 23px;
      border: 0;
      border-radius: 999px;
      color: #fffdf7;
      background: var(--brown);
      cursor: pointer;
      font-weight: 900;
      transition: transform .18s ease, background .18s ease;
    }

    .reset:hover, .reset:focus-visible { transform: translateY(-2px); background: #805a34; outline: 3px solid #ffe386; outline-offset: 3px; }

    footer { margin-top: 20px; text-align: center; color: #a28155; font-size: .9rem; }

    @media (max-width: 680px) {
      .app { width: min(100% - 20px, 560px); padding-top: 25px; }
      .panel { padding: 20px 16px; border-radius: 23px; }
      .mbti-grid { grid-template-columns: repeat(2, 1fr); gap: 9px; }
      .mbti-button { min-height: 56px; font-size: 1.05rem; }
      .result-top { display: block; }
      .result h2 { margin-bottom: 20px; }
      .result-layout { grid-template-columns: 1fr; gap: 16px; }
      .pokemon-card { min-height: 230px; }
      .compatibility { align-items: flex-start; flex-direction: column; gap: 5px; }
    }
  </style>
</head>
<body>
  <main class="app">
    <header>
      <span class="eyebrow">포켓몬 성격 도감</span>
      <h1>MBTI로 포켓몬 찾기</h1>
      <p class="subtitle">나와 꼭 닮은 포켓몬은 누구일까요?</p>
    </header>

    <section class="panel" aria-labelledby="question-title">
      <h2 class="question-title" id="question-title">나의 MBTI를 골라 주세요</h2>
      <p class="question-help">16가지 유형 중 하나를 누르면 포켓몬을 찾아드려요!</p>
      <div class="mbti-grid" id="mbtiGrid" aria-label="MBTI 유형 선택"></div>

      <section class="result" id="result" aria-live="polite">
        <div class="result-top">
          <div>
            <span class="type-badge">나의 MBTI · <span id="typeName">-</span></span>
            <h2 id="pokemonName">-</h2>
          </div>
        </div>

        <div class="result-layout">
          <div class="pokemon-card" aria-label="포켓몬 이모지">
            <div class="pokemon-emoji" id="pokemonEmoji">✨</div>
          </div>
          <div class="reason-box">
            <h3>왜 잘 어울릴까요?</h3>
            <p id="reason">-</p>
          </div>
        </div>

        <div class="compatibility">
          <span>💛 잘 맞는 유형</span>
          <strong id="compatibility">-</strong>
          <span id="compatibilityText">서로의 장점을 더 빛나게 해주는 조합이에요.</span>
        </div>
        <button class="reset" id="resetButton" type="button">↩ 다시 고르기</button>
      </section>
    </section>
    <footer>재미로 보는 포켓몬 성격 매칭이에요!</footer>
  </main>

  <script>
    const pokemonData = {
      ISTJ: { name: "마자용", emoji: "🟦", reason: "차분하고 책임감이 강한 ISTJ처럼,\\n묵묵히 자기 할 일을 끝까지 해내는 포켓몬이에요.\\n한번 정한 약속은 꼭 지키는 믿음직한 친구랍니다.", match: "ESFP", matchText: "성실함과 즐거움이 만나 일상이 더 활기차져요." },
      ISFJ: { name: "이브이", emoji: "🦊", reason: "따뜻한 마음으로 주변을 살피는 ISFJ처럼,\\n상대에 맞춰 무한히 성장할 수 있는 포켓몬이에요.\\n작은 배려를 소중히 여기는 사랑스러운 친구랍니다.", match: "ESTP", matchText: "서로의 다정함과 용기가 멋진 균형을 만들어요." },
      INFJ: { name: "가디안", emoji: "🧚", reason: "깊은 통찰력과 다정함을 가진 INFJ처럼,\\n소중한 사람을 위해 놀라운 힘을 발휘해요.\\n조용하지만 마음속에는 큰 이상을 품고 있답니다.", match: "ENFP", matchText: "깊은 생각과 반짝이는 아이디어를 나눌 수 있어요." },
      INTJ: { name: "뮤츠", emoji: "🧬", reason: "똑똑하고 독립적인 INTJ처럼,\\n자신만의 목표를 향해 끈기 있게 나아가요.\\n남들이 생각하지 못한 방법을 찾아내는 전략가예요.", match: "ENTP", matchText: "날카로운 계획과 자유로운 발상이 서로를 자극해요." },
      ISTP: { name: "루카리오", emoji: "🐺", reason: "침착하고 실용적인 ISTP처럼,\\n상황을 빠르게 파악하고 멋지게 해결해요.\\n말보다 행동으로 보여주는 믿음직한 파트너랍니다.", match: "ESFJ", matchText: "실행력과 따뜻한 응원이 만나 든든한 팀이 돼요." },
      ISFP: { name: "치라미", emoji: "🐭", reason: "부드럽고 감각적인 ISFP처럼,\\n작은 아름다움과 행복을 소중히 여겨요.\\n자연스럽고 편안한 매력으로 모두의 마음을 녹인답니다.", match: "ENFJ", matchText: "섬세한 감성과 따뜻한 리더십이 서로를 보완해요." },
      INFP: { name: "쉐이미", emoji: "🌼", reason: "순수하고 상상력이 풍부한 INFP처럼,\\n세상을 더 아름답게 만드는 따뜻한 마음을 가졌어요.\\n조용해 보여도 마음속에는 멋진 이야기가 가득하답니다.", match: "ENFJ", matchText: "꿈을 응원해주는 마음과 깊은 감성이 잘 통하는 조합이에요." },
      INTP: { name: "메타몽", emoji: "🟣", reason: "호기심 많고 유연한 INTP처럼,\\n새로운 것을 관찰하고 자유롭게 생각해요.\\n어떤 모습으로든 변할 수 있는 무한한 가능성의 친구예요.", match: "ENTJ", matchText: "기발한 아이디어가 멋진 계획을 만나 현실이 돼요." },
      ESTP: { name: "개굴닌자", emoji: "🐸", reason: "대담하고 순발력 넘치는 ESTP처럼,\\n눈앞의 순간을 즐기며 빠르게 움직여요.\\n위기에서도 재치와 실력으로 길을 만들어낸답니다.", match: "ISFJ", matchText: "모험심과 세심한 배려가 서로에게 힘이 돼요." },
      ESFP: { name: "피카츄", emoji: "⚡", reason: "밝고 에너지 넘치는 ESFP처럼,\\n어디서든 분위기를 즐겁게 만들어줘요.\\n친구들과 함께할 때 가장 반짝이는 사랑받는 포켓몬이에요.", match: "ISTJ", matchText: "즐거운 에너지와 든든한 책임감이 잘 어울려요." },
      ENFP: { name: "토게피", emoji: "🥚", reason: "통통 튀는 아이디어와 따뜻한 마음을 가진 ENFP처럼,\\n주변 사람들에게 행복과 희망을 나눠줘요.\\n새로운 만남과 모험을 진심으로 좋아한답니다.", match: "INFJ", matchText: "상상력과 깊은 이해가 만나 특별한 이야기를 만들어요." },
      ENTP: { name: "팬텀", emoji: "👻", reason: "재치 있고 호기심 많은 ENTP처럼,\\n재미있는 장난과 새로운 발상으로 모두를 놀라게 해요.\\n정해진 답보다 색다른 가능성을 찾아가는 친구랍니다.", match: "INTJ", matchText: "끝없는 토론과 치밀한 전략이 놀라운 결과를 만들어요." },
      ESTJ: { name: "보스로라", emoji: "🦖", reason: "당당하고 추진력 있는 ESTJ처럼,\\n목표를 세우면 힘차게 앞장서서 해내요.\\n주변을 지키고 이끄는 든든한 리더 타입이에요.", match: "ISFP", matchText: "강한 추진력과 부드러운 감성이 서로를 채워줘요." },
      ESFJ: { name: "해피너스", emoji: "🥚", reason: "사교적이고 다정한 ESFJ처럼,\\n친구들의 기분을 살피고 행복을 나눠줘요.\\n곁에 있으면 마음이 편안해지는 최고의 응원군이에요.", match: "ISTP", matchText: "따뜻한 응원과 침착한 해결력이 든든한 조합을 이뤄요." },
      ENFJ: { name: "루차불", emoji: "🤼", reason: "사람을 이끄는 따뜻한 ENFJ처럼,\\n모두에게 용기를 주고 함께 성장하도록 도와줘요.\\n열정과 배려를 동시에 가진 멋진 리더예요.", match: "INFP", matchText: "서로의 꿈을 발견하고 진심으로 응원해줄 수 있어요." },
      ENTJ: { name: "레쿠쟈", emoji: "🐉", reason: "결단력 있고 큰 그림을 보는 ENTJ처럼,\\n높은 목표를 향해 거침없이 날아가요.\\n강한 의지와 카리스마로 길을 개척하는 리더랍니다.", match: "INTP", matchText: "큰 비전과 독창적인 분석이 완벽한 시너지를 내요." }
    };

    const types = Object.keys(pokemonData);
    const grid = document.getElementById("mbtiGrid");
    const result = document.getElementById("result");

    types.forEach(type => {
      const button = document.createElement("button");
      button.className = "mbti-button";
      button.type = "button";
      button.textContent = type;
      button.setAttribute("aria-label", `${type} 선택`);
      button.addEventListener("click", () => showResult(type, button));
      grid.appendChild(button);
    });

    function showResult(type, selectedButton) {
      const data = pokemonData[type];
      document.querySelectorAll(".mbti-button").forEach(button => button.classList.remove("selected"));
      selectedButton.classList.add("selected");
      document.getElementById("typeName").textContent = type;
      document.getElementById("pokemonName").textContent = data.name;
      document.getElementById("pokemonEmoji").textContent = data.emoji;
      document.getElementById("reason").innerHTML = data.reason.replace(/\\n/g, "<br>");
      document.getElementById("compatibility").textContent = data.match;
      document.getElementById("compatibilityText").textContent = data.matchText;
      result.classList.add("show");
      result.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    document.getElementById("resetButton").addEventListener("click", () => {
      result.classList.remove("show");
      document.querySelectorAll(".mbti-button").forEach(button => button.classList.remove("selected"));
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  </script>
</body>
</html>
"""

st.iframe(html_code, height=950)
