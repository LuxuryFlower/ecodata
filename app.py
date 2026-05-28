import html
import textwrap
from typing import Any


PRODUCTS = {
    "유한락스": {
        "tags": ["CHLORINE_BASED", "ALKALINE", "VENTILATION_REQUIRED"],
        "type": "염소계 표백제",
    },
    "강력 변기세제": {
        "tags": ["ACIDIC", "VENTILATION_REQUIRED"],
        "type": "산성 세정제",
    },
    "배수구 클리너": {
        "tags": ["STRONG_ALKALINE", "SKIN_EYE_IRRITANT"],
        "type": "강알칼리성 세정제",
    },
    "곰팡이 제거제": {
        "tags": ["CHLORINE_BASED", "VENTILATION_REQUIRED"],
        "type": "염소계 세정제",
    },
    "살충제": {
        "tags": ["AEROSOL", "INSECTICIDE", "PET_CAUTION"],
        "type": "에어로졸 살충제",
    },
    "유리 세정제": {
        "tags": ["GENERAL_CLEANER"],
        "type": "일반 세정제",
    },
    "주방 세정제": {
        "tags": ["GENERAL_CLEANER", "SKIN_EYE_IRRITANT"],
        "type": "일반 주방 세정제",
    },
    "에어로졸 방향제": {
        "tags": ["AEROSOL", "PET_CAUTION"],
        "type": "에어로졸 방향제",
    },
}


RED_RESULT = {
    "level": "RED",
    "title": "🚨 빨강: 절대 같이 쓰지 마세요",
    "reason": "염소계 제품과 산성 제품 조합입니다.",
    "easy": "함께 쓰면 눈과 폐를 자극하는 유해가스가 생길 수 있습니다.",
    "actions": [
        "두 제품을 같은 공간에서 연속 사용하지 마세요.",
        "이미 함께 사용했다면 즉시 창문을 열고 밖으로 나오세요.",
        "눈이 따갑거나 숨이 차면 119 또는 의료기관에 문의하세요.",
    ],
    "safe_order": [
        "산성 세정제를 먼저 사용했다면 물로 충분히 헹구세요.",
        "최소 30분 이상 환기하세요.",
        "같은 공간에서 염소계 제품 사용은 피하세요.",
        "두 제품을 절대 섞지 마세요.",
    ],
}


YELLOW_RESULT = {
    "level": "YELLOW",
    "title": "⚠️ 노랑: 환기와 보관에 주의하세요",
    "reason": "분사 후 공기 중에 남은 성분을 흡입할 수 있습니다.",
    "easy": "밀폐된 공간에서 사용하면 호흡기 자극이 생길 수 있고, 영유아와 반려동물에게 더 위험할 수 있습니다.",
    "actions": [
        "사용 후 최소 30분 이상 창문을 열어 환기하세요.",
        "영유아와 반려동물은 환기 후 들어오게 하세요.",
        "보일러실이나 화기 근처에는 보관하지 마세요.",
    ],
    "safe_order": [
        "사용 전 제품 라벨을 확인하세요.",
        "사용 중 창문을 열어두세요.",
        "사용 후 손을 씻으세요.",
        "어린이 손이 닿지 않는 곳에 보관하세요.",
    ],
}


GREEN_RESULT = {
    "level": "GREEN",
    "title": "✅ 초록: 기본 주의사항을 지키면 사용 가능",
    "reason": "현재 선택한 제품 조합에서 고위험 혼용 조합은 확인되지 않았습니다.",
    "easy": "단독 사용 또는 일반 세정제 조합은 기본 주의사항을 지키면 사용할 수 있습니다.",
    "actions": [
        "사용 전 제품 라벨을 확인하세요.",
        "사용 중에는 창문을 조금 열어 두세요.",
        "사용 후에는 손을 씻어 주세요.",
    ],
    "safe_order": [
        "다른 세제와 섞지 않기",
        "어린이 손이 닿지 않는 곳에 보관",
        "눈에 들어가면 물로 충분히 씻기",
        "직사광선과 고온 장소 피하기",
    ],
}


STATUS_THEME = {
    "RED": {
        "class_name": "red",
        "accent": "#dc2626",
        "background": "#ef1515",
        "soft": "#fff1f2",
        "reason_label": "위험 이유:",
        "rule_label": "안전한 청소 순서:",
        "hero_icon": "!",
        "visual_badge": "절대 혼합 금지",
    },
    "YELLOW": {
        "class_name": "yellow",
        "accent": "#f59e0b",
        "background": "#ffd400",
        "soft": "#fff7d6",
        "reason_label": "주의 이유:",
        "rule_label": "안전한 사용 수칙:",
        "hero_icon": "!",
        "visual_badge": "환기 필수",
    },
    "GREEN": {
        "class_name": "green",
        "accent": "#16a34a",
        "background": "#12b943",
        "soft": "#ecfdf3",
        "reason_label": "안심 이유:",
        "rule_label": "안전한 사용 수칙:",
        "hero_icon": "✓",
        "visual_badge": "기본 사용 가능",
    },
}


PERSONA_CARD = {
    "title": "100만 합성 국민 안전 안내문 내구성 테스트",
    "content": (
        "NVIDIA Nemotron-Personas-Korea와 같은 한국형 합성 페르소나 데이터를 활용해, "
        "연령·직업·교육수준·거주지역별로 안전 안내문이 이해 가능한지 사전 점검하는 구조입니다. "
        "화학 위험 판정에는 사용하지 않고, 경고 문구와 UI가 다양한 국민 유형에게 이해되는지 검증하는 데 활용합니다."
    ),
    "examples": [
        "고령층: 큰글씨·음성 안내 강화",
        "1인 가구: 짧은 행동지시 중심",
        "소규모 자영업자: 반복 사용·보관 주의 강화",
        "농촌 거주자: 살충제·방역제 보관 주의 강화",
    ],
}


def collect_tags(selected_products: list[str]) -> set[str]:
    tags: set[str] = set()
    for product_name in selected_products:
        tags.update(PRODUCTS[product_name]["tags"])
    return tags


def get_status_theme(level: str) -> dict[str, str]:
    return STATUS_THEME[level]


def build_custom_guides(
    housing: str,
    family: str,
    has_pet: str,
    cleaning_type: str,
    label_discomfort: str,
) -> list[str]:
    guides = []

    if has_pet == "있음":
        guides.append("반려동물이 있는 가정이므로 살충제·방향제 사용 후 재입실 시간을 먼저 확인하세요.")
    if family == "영유아":
        guides.append("영유아가 있는 가정이므로 제품은 아이 손이 닿지 않는 곳에 보관하세요.")
    if family == "고령자" or label_discomfort == "불편함":
        guides.append("큰글씨와 음성 안내가 필요한 사용자에게는 핵심 행동 3가지를 먼저 보여주는 방식이 적합합니다.")
    if housing in ["원룸", "고시원"]:
        guides.append("공간이 좁을 수 있어 환기 시간과 연속 사용 금지 안내를 강화합니다.")
    if cleaning_type == "매장 청소":
        guides.append("반복 사용 가능성이 있으므로 보관 위치와 작업 후 환기 시간을 반드시 확인하세요.")
    if cleaning_type == "창고 정리":
        guides.append("밀폐공간일 수 있으므로 사용 전후 환기를 먼저 확인하세요.")

    return guides or ["현재 입력한 생활유형에서는 기본 안전 안내를 우선 적용합니다."]


def evaluate_safety(
    selected_products: list[str] | None,
    housing: str,
    family: str,
    has_pet: str,
    cleaning_type: str,
    label_discomfort: str,
) -> dict[str, Any]:
    selected_products = selected_products or []
    all_tags = collect_tags(selected_products)

    if "CHLORINE_BASED" in all_tags and "ACIDIC" in all_tags:
        base_result = RED_RESULT
    elif all_tags.intersection({"AEROSOL", "INSECTICIDE", "PET_CAUTION"}):
        base_result = YELLOW_RESULT
    elif all_tags.intersection({"STRONG_ALKALINE", "SKIN_EYE_IRRITANT"}):
        base_result = YELLOW_RESULT
    else:
        base_result = GREEN_RESULT

    return {
        **base_result,
        "selected_products": selected_products,
        "tags": sorted(all_tags),
        "product_types": {name: PRODUCTS[name]["type"] for name in selected_products},
        "custom_guides": build_custom_guides(housing, family, has_pet, cleaning_type, label_discomfort),
    }


def escape_list(items: list[str], ordered: bool = False) -> str:
    tag = "ol" if ordered else "ul"
    escaped_items = "".join(f"<li>{html.escape(item)}</li>" for item in items)
    return f"<{tag}>{escaped_items}</{tag}>"


def numbered_items(items: list[str]) -> str:
    return "".join(
        f"<div class='number-row'><span>{idx}</span><p>{html.escape(item)}</p></div>"
        for idx, item in enumerate(items, start=1)
    )


def clean_markup(markup: str) -> str:
    return textwrap.dedent(markup).strip()


def product_scene(result: dict[str, Any]) -> str:
    selected = result["selected_products"]
    level = result["level"]
    first = selected[0] if selected else "제품"
    second = selected[1] if len(selected) > 1 else ""

    if level == "RED":
        right = second or "산성 세정제"
        return clean_markup(f"""
        <div class="product-duo">
          <div class="product-item bleach-bottle"><span>유한<br>락스</span></div>
          <div class="plus-mark">+</div>
          <div class="product-item toilet-bottle"><span>강력<br>변기세제</span></div>
        </div>
        <div class="visual-title">{html.escape(first)} <b>+</b> {html.escape(right)}</div>
        """)

    if level == "YELLOW":
        product_name = first if first != "살충제" else "해충 퇴치 스프레이"
        return clean_markup(f"""
        <div class="product-duo yellow-scene">
          <div class="product-item spray-can"><span>해충<br>스프레이</span></div>
          <div class="air-flow">⌁</div>
          <div class="room-scene"><span>창문</span><span>보관함</span></div>
        </div>
        <div class="visual-title">{html.escape(product_name)} <em>⚠ 환기 필수</em></div>
        """)

    product_name = first if first != "유리 세정제" else "유리 세정 스프레이"
    return clean_markup(f"""
    <div class="product-duo green-scene">
      <div class="product-item glass-spray"><span>유리<br>클리너</span></div>
      <div class="sparkle">✦</div>
      <div class="kitchen-scene"><span></span></div>
    </div>
    <div class="visual-title">{html.escape(product_name)} <em>✓ 기본 사용 가능</em></div>
    """)


def render_app_header(theme: dict[str, str]) -> str:
    return clean_markup(f"""
    <div class="phone-status">
      <span>9:41</span>
      <span class="status-icons">▮▮▮  Wi-Fi  ▰</span>
    </div>
    <header class="consumer-safety-header">
      <button class="chrome-button" aria-label="메뉴">☰</button>
      <div class="brand-lockup">
        <div class="brand-shield" style="--shield-accent:{theme["accent"]};">◆</div>
        <div>
          <h1>소비자안전</h1>
          <p>생활 속 안전을 지키는 습관</p>
        </div>
      </div>
      <button class="chrome-button" aria-label="알림">♡</button>
    </header>
    """)


def render_bottom_nav() -> str:
    return clean_markup("""
    <nav class="bottom-nav">
      <span class="active">⌂<small>홈</small></span>
      <span>⌾<small>안전정보</small></span>
      <span>⌕<small>제품조회</small></span>
      <span>▱<small>생활안전팁</small></span>
      <span>•••<small>더보기</small></span>
    </nav>
    """)


def render_icon_card(
    title: str,
    body: str | list[str],
    icon: str,
    tone: str,
    ordered: bool = False,
    extra_class: str = "",
) -> str:
    if isinstance(body, list):
        content = numbered_items(body) if ordered else escape_list(body)
    else:
        content = f"<p>{html.escape(body)}</p>"

    return clean_markup(f"""
    <article class="info-card {tone} {extra_class}">
      <div class="icon-tile"><span>{html.escape(icon)}</span></div>
      <div class="card-copy">
        <h3>{html.escape(title)}</h3>
        {content}
      </div>
    </article>
    """)


def render_result(result: dict[str, Any]) -> str:
    theme = get_status_theme(result["level"])
    class_name = theme["class_name"]

    return clean_markup(f"""
    <section class="phone-screen {class_name}">
      {render_app_header(theme)}
      <main class="result-shell">
        <article class="result-hero {class_name}">
          <div class="hero-title-row">
            <span class="hero-alert">{html.escape(theme["hero_icon"])}</span>
            <h2>{html.escape(result["title"])}</h2>
          </div>
          <div class="result-visual-panel">
            {product_scene(result)}
          </div>
        </article>

        {render_icon_card(theme["reason_label"], result["reason"], "!", class_name)}
        {render_icon_card("쉬운 말 안내:", result["easy"], "말", "blue")}
        {render_icon_card("해야 할 일:", result["actions"], "✓", "green", ordered=True)}
        {render_icon_card(theme["rule_label"], result["safe_order"], "✓", "purple", ordered=True)}
        {render_icon_card("생활유형 맞춤 안내:", result["custom_guides"], "i", "navy")}
        {render_icon_card(PERSONA_CARD["title"], PERSONA_CARD["content"], "AI", "persona")}
        {render_icon_card("예시:", PERSONA_CARD["examples"], "AB", "persona")}
      </main>
      {render_bottom_nav()}
    </section>
    """)


def render_input_header() -> str:
    return clean_markup(f"""
    <section class="phone-screen input-phone">
      {render_app_header({"accent": "#1558d6"})}
      <main class="input-intro">
        <div class="input-hero-card">
          <span>같이써도돼?</span>
          <h2>오늘 쓸 제품을 고르고<br>안전 조합을 확인하세요</h2>
          <p>룰 기반 데모 판정입니다. 실제 화학 안전 판단을 대체하지 않습니다.</p>
        </div>
      </main>
    </section>
    """)


def render_empty_state(message: str) -> str:
    return clean_markup(f"""
    <section class="empty-card">
      <h3>{html.escape(message)}</h3>
      <p>오늘 사용할 생활화학제품을 1~5개 선택하면 룰 기반 안전 검사를 시작할 수 있습니다.</p>
    </section>
    """)


def inject_styles() -> None:
    import streamlit as st

    st.html(
        """
        <style>
        :root {
          --ink: #111827;
          --muted: #5c6675;
          --line: #e8edf4;
          --card: #ffffff;
          --blue: #1264d8;
          --navy: #08245c;
          --red: #ef1515;
          --yellow: #ffd400;
          --green: #12b943;
          --purple: #5936d8;
        }

        header[data-testid="stHeader"] {
          display: none;
        }

        .stApp {
          background: #f4f7fb;
          color: var(--ink);
        }

        .block-container {
          max-width: 476px;
          padding: 0 10px 32px;
        }

        .phone-screen {
          position: relative;
          margin: 0 auto 18px;
          max-width: 440px;
          min-height: 92vh;
          padding: 12px 18px 86px;
          border-radius: 28px;
          background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
          box-shadow: 0 18px 48px rgba(15, 23, 42, 0.12);
          overflow: hidden;
        }

        .phone-status {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 2px 14px 18px;
          font-size: 16px;
          font-weight: 900;
          color: #0a0f1d;
        }

        .status-icons {
          font-size: 12px;
          letter-spacing: 0;
        }

        .consumer-safety-header {
          display: grid;
          grid-template-columns: 44px 1fr 44px;
          align-items: center;
          gap: 6px;
          margin-bottom: 18px;
        }

        .chrome-button {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          width: 40px;
          height: 40px;
          border: 0;
          background: transparent;
          color: #071225;
          font-size: 28px;
          font-weight: 900;
        }

        .brand-lockup {
          display: flex;
          justify-content: center;
          align-items: center;
          gap: 12px;
          min-width: 0;
        }

        .brand-shield {
          display: inline-flex;
          justify-content: center;
          align-items: center;
          width: 50px;
          height: 58px;
          color: var(--shield-accent);
          font-size: 24px;
          border: 6px solid #1558d6;
          border-radius: 26px 26px 32px 32px;
          background: #ffffff;
          box-shadow: inset 0 0 0 4px #eff6ff;
        }

        .brand-lockup h1 {
          margin: 0;
          font-size: 25px;
          line-height: 1.05;
          color: var(--navy);
          letter-spacing: 0;
          font-weight: 1000;
        }

        .brand-lockup p {
          margin: 4px 0 0;
          color: #1f2937;
          font-size: 13px;
          font-weight: 650;
        }

        .result-shell {
          display: grid;
          gap: 12px;
        }

        .result-hero {
          padding: 18px 10px 10px;
          border-radius: 20px;
          box-shadow: 0 12px 24px rgba(15, 23, 42, 0.16);
        }

        .result-hero.red {
          background: radial-gradient(circle at 20% 10%, #ff5048, #ef1515 62%, #dc0c0c);
        }

        .result-hero.yellow {
          background: radial-gradient(circle at 20% 10%, #ffea5c, #ffd400 60%, #ffc400);
        }

        .result-hero.green {
          background: radial-gradient(circle at 20% 10%, #38db69, #12b943 60%, #0aa235);
        }

        .hero-title-row {
          display: flex;
          align-items: center;
          gap: 12px;
          padding: 0 8px 14px;
        }

        .hero-alert {
          display: inline-flex;
          justify-content: center;
          align-items: center;
          width: 54px;
          height: 54px;
          border-radius: 18px;
          background: #ffffff;
          color: inherit;
          font-size: 36px;
          font-weight: 1000;
          line-height: 1;
          box-shadow: 0 8px 18px rgba(0, 0, 0, 0.12);
        }

        .red .hero-alert {
          color: var(--red);
        }

        .yellow .hero-alert {
          color: #f59e0b;
        }

        .green .hero-alert {
          color: var(--green);
        }

        .hero-title-row h2 {
          margin: 0;
          color: #ffffff;
          font-size: 27px;
          line-height: 1.12;
          letter-spacing: 0;
          font-weight: 1000;
          text-shadow: 0 2px 0 rgba(0, 0, 0, 0.12);
        }

        .yellow .hero-title-row h2 {
          color: #231f0a;
          text-shadow: 0 2px 0 rgba(255, 255, 255, 0.35);
        }

        .result-visual-panel {
          min-height: 228px;
          padding: 14px 14px 12px;
          border-radius: 16px;
          background:
            radial-gradient(circle at 30% 20%, rgba(255,255,255,0.8), transparent 34%),
            linear-gradient(180deg, #ffffff, #f8fafc);
          box-shadow: inset 0 0 0 1px rgba(15, 23, 42, 0.08);
          overflow: hidden;
        }

        .product-duo {
          display: grid;
          grid-template-columns: 1fr 54px 1fr;
          align-items: center;
          gap: 10px;
          min-height: 150px;
        }

        .product-item {
          position: relative;
          display: flex;
          align-items: center;
          justify-content: center;
          justify-self: center;
          color: #ffffff;
          font-size: 17px;
          line-height: 1.08;
          font-weight: 1000;
          text-align: center;
          filter: drop-shadow(0 12px 12px rgba(15, 23, 42, 0.18));
        }

        .bleach-bottle {
          width: 88px;
          height: 116px;
          border-radius: 22px 32px 18px 18px;
          background: linear-gradient(160deg, #ffffff 0 32%, #f8fafc 33% 55%, #1457bd 56% 75%, #e72828 76%);
          color: #ffffff;
        }

        .toilet-bottle {
          width: 76px;
          height: 128px;
          border-radius: 26px 18px 18px 18px;
          transform: skew(-7deg);
          background: linear-gradient(150deg, #154b9f, #082e75 62%, #0b2258);
        }

        .spray-can {
          width: 80px;
          height: 140px;
          border-radius: 24px 24px 16px 16px;
          background: linear-gradient(180deg, #111827 0 14%, #0c65c8 15% 74%, #092a78 75%);
        }

        .glass-spray {
          width: 92px;
          height: 142px;
          border-radius: 22px;
          background: linear-gradient(180deg, #f8fbff 0 20%, #bfefff 21% 78%, #68d5ff 79%);
          color: #0e67c8;
        }

        .plus-mark {
          display: flex;
          justify-content: center;
          align-items: center;
          width: 54px;
          height: 54px;
          border-radius: 50%;
          background: #ef1515;
          color: white;
          font-size: 44px;
          font-weight: 1000;
          box-shadow: 0 10px 16px rgba(239, 21, 21, 0.28);
        }

        .air-flow,
        .sparkle {
          color: #ffd400;
          font-size: 52px;
          font-weight: 1000;
          text-align: center;
        }

        .room-scene,
        .kitchen-scene {
          height: 138px;
          border-radius: 16px;
          background:
            linear-gradient(90deg, rgba(255,255,255,0.8) 0 45%, transparent 46%),
            linear-gradient(180deg, #dff4ff, #fff5df);
          box-shadow: inset 0 0 0 1px rgba(15, 23, 42, 0.08);
          display: grid;
          grid-template-columns: 1fr 1fr;
          align-items: end;
          padding: 10px;
          color: #6b7280;
          font-size: 12px;
          font-weight: 800;
        }

        .kitchen-scene {
          background:
            linear-gradient(90deg, #dff4ff 0 48%, #fff8e8 49%),
            linear-gradient(180deg, #ffffff, #eefdf3);
        }

        .visual-title {
          display: flex;
          align-items: center;
          justify-content: center;
          gap: 12px;
          margin-top: 8px;
          color: #111827;
          font-size: 27px;
          line-height: 1.2;
          font-weight: 1000;
          letter-spacing: 0;
          text-align: center;
        }

        .visual-title b {
          color: #ef1515;
        }

        .visual-title em {
          display: inline-flex;
          align-items: center;
          padding: 7px 12px;
          border-radius: 999px;
          background: currentColor;
          color: white;
          font-size: 17px;
          font-style: normal;
          line-height: 1;
          white-space: nowrap;
        }

        .yellow .visual-title em {
          background: #ffe76f;
          color: #342800;
        }

        .green .visual-title em {
          background: #12b943;
          color: #ffffff;
        }

        .info-card {
          display: grid;
          grid-template-columns: 82px 1fr;
          gap: 16px;
          align-items: center;
          min-height: 116px;
          padding: 14px 16px;
          border-radius: 18px;
          background: #ffffff;
          box-shadow: 0 10px 24px rgba(15, 23, 42, 0.08);
          border: 1px solid rgba(15, 23, 42, 0.05);
        }

        .icon-tile {
          display: flex;
          justify-content: center;
          align-items: center;
          width: 82px;
          height: 82px;
          border-radius: 18px;
          background: #f3f7ff;
        }

        .icon-tile span {
          display: inline-flex;
          justify-content: center;
          align-items: center;
          width: 54px;
          height: 54px;
          border-radius: 50%;
          color: #ffffff;
          font-size: 26px;
          font-weight: 1000;
        }

        .info-card.red .icon-tile,
        .info-card.yellow .icon-tile,
        .info-card.green .icon-tile {
          color: var(--red);
          background: #fff4f4;
        }

        .info-card.red .icon-tile span {
          background: var(--red);
        }

        .info-card.yellow .icon-tile {
          color: #f59e0b;
          background: #fff9df;
        }

        .info-card.yellow .icon-tile span {
          background: #f59e0b;
        }

        .info-card.green .icon-tile {
          color: #16a34a;
          background: #effdf4;
        }

        .info-card.green .icon-tile span {
          background: #16a34a;
        }

        .info-card.blue .icon-tile {
          color: var(--blue);
          background: #eff7ff;
        }

        .info-card.blue .icon-tile span {
          background: var(--blue);
        }

        .info-card.purple .icon-tile {
          color: var(--purple);
          background: #f5f0ff;
        }

        .info-card.purple .icon-tile span {
          background: var(--purple);
        }

        .info-card.navy .icon-tile,
        .info-card.persona .icon-tile {
          color: #1558d6;
          background: #eef5ff;
        }

        .info-card.navy .icon-tile span,
        .info-card.persona .icon-tile span {
          background: #1558d6;
        }

        .card-copy h3 {
          margin: 0 0 6px;
          color: #14923d;
          font-size: 22px;
          line-height: 1.2;
          font-weight: 1000;
          letter-spacing: 0;
        }

        .info-card.red .card-copy h3 {
          color: #ef1515;
        }

        .info-card.yellow .card-copy h3 {
          color: #f59e0b;
        }

        .info-card.blue .card-copy h3 {
          color: #1264d8;
        }

        .info-card.purple .card-copy h3 {
          color: #5936d8;
        }

        .info-card.navy .card-copy h3,
        .info-card.persona .card-copy h3 {
          color: #0b367c;
        }

        .card-copy p,
        .card-copy li {
          margin: 0;
          color: #111827;
          font-size: 17px;
          line-height: 1.52;
          font-weight: 650;
        }

        .card-copy ul {
          margin: 0;
          padding-left: 19px;
        }

        .number-row {
          display: grid;
          grid-template-columns: 24px 1fr;
          gap: 8px;
          align-items: start;
          margin: 3px 0;
        }

        .number-row span {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          width: 22px;
          height: 22px;
          border-radius: 50%;
          background: #159947;
          color: white;
          font-size: 13px;
          font-weight: 1000;
        }

        .purple .number-row span {
          background: #5936d8;
        }

        .bottom-nav {
          position: absolute;
          left: 0;
          right: 0;
          bottom: 0;
          display: grid;
          grid-template-columns: repeat(5, 1fr);
          align-items: center;
          height: 74px;
          padding: 8px 6px 10px;
          border-top: 1px solid rgba(15, 23, 42, 0.08);
          background: rgba(255, 255, 255, 0.96);
          backdrop-filter: blur(12px);
        }

        .bottom-nav span {
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          gap: 2px;
          color: #4b5563;
          font-size: 26px;
          line-height: 1;
          font-weight: 800;
        }

        .bottom-nav small {
          font-size: 11px;
          font-weight: 800;
        }

        .bottom-nav .active {
          color: #1264d8;
        }

        .input-phone {
          min-height: auto;
          padding-bottom: 20px;
        }

        .input-intro {
          padding-bottom: 0;
        }

        .input-hero-card,
        .input-card,
        .empty-card {
          border-radius: 20px;
          background: #ffffff;
          box-shadow: 0 10px 24px rgba(15, 23, 42, 0.08);
          border: 1px solid rgba(15, 23, 42, 0.05);
        }

        .input-hero-card {
          padding: 22px;
          background: linear-gradient(135deg, #0f5bd7, #10b981);
          color: #ffffff;
        }

        .input-hero-card span {
          font-weight: 900;
          opacity: 0.86;
        }

        .input-hero-card h2 {
          margin: 8px 0;
          font-size: 25px;
          line-height: 1.22;
          letter-spacing: 0;
        }

        .input-hero-card p {
          margin: 0;
          font-size: 14px;
          line-height: 1.5;
          opacity: 0.88;
        }

        .input-card {
          padding: 16px;
          margin: 12px 0;
        }

        .input-card h3 {
          margin: 0 0 8px;
          font-size: 19px;
          font-weight: 1000;
          color: #08245c;
        }

        .empty-card {
          padding: 18px;
          margin: 12px 0;
        }

        div.stButton > button {
          min-height: 50px;
          border-radius: 16px;
          font-size: 18px;
          font-weight: 900;
          width: 100%;
        }

        [data-baseweb="select"] > div,
        div[role="radiogroup"] label {
          border-radius: 14px;
        }

        @media (max-width: 520px) {
          .block-container {
            padding-left: 0;
            padding-right: 0;
          }

          .phone-screen {
            max-width: none;
            min-height: 100vh;
            border-radius: 0;
            margin-bottom: 0;
            box-shadow: none;
          }

          .hero-title-row h2 {
            font-size: 24px;
          }

          .visual-title {
            font-size: 22px;
          }

          .info-card {
            grid-template-columns: 72px 1fr;
            gap: 12px;
          }

          .icon-tile {
            width: 72px;
            height: 72px;
          }

          .card-copy h3 {
            font-size: 20px;
          }

          .card-copy p,
          .card-copy li {
            font-size: 15px;
          }
        }
        </style>
        """
    )


def run_streamlit_app() -> None:
    import streamlit as st

    st.set_page_config(
        page_title="같이써도돼?",
        page_icon="✅",
        layout="centered",
        initial_sidebar_state="collapsed",
    )
    inject_styles()

    if "last_result" not in st.session_state:
        st.session_state.last_result = None

    if st.session_state.last_result:
        st.html(render_result(st.session_state.last_result))
        if st.button("다시 검사하기", type="secondary"):
            st.session_state.last_result = None
            st.rerun()
        return

    st.html(render_input_header())

    with st.container():
        st.html('<div class="input-card"><h3>오늘 사용할 제품 선택</h3></div>')
        selected_products = st.multiselect(
            label="제품은 1~5개까지 선택할 수 있습니다.",
            options=list(PRODUCTS.keys()),
            placeholder="오늘 사용할 제품을 선택하세요",
            label_visibility="collapsed",
        )

        st.html('<div class="input-card"><h3>생활유형 5문항</h3></div>')
        housing = st.radio("주거형태", ["아파트", "원룸", "고시원", "단독주택", "상가"], horizontal=True)
        family = st.radio("함께 사는 가족", ["혼자 거주", "영유아", "고령자", "다문화 가정"], horizontal=True)
        has_pet = st.radio("반려동물이 있나요?", ["있음", "없음"], index=1, horizontal=True)
        cleaning_type = st.radio(
            "주로 어떤 청소를 하나요?",
            ["화장실 청소", "주방 청소", "방역", "창고 정리", "매장 청소"],
            horizontal=True,
        )
        label_discomfort = st.radio("라벨 글씨를 읽기 불편한가요?", ["불편함", "괜찮음"], index=1, horizontal=True)

        if st.button("안전 검사하기", type="primary"):
            if not selected_products:
                st.html(render_empty_state("제품을 선택해 주세요"))
            elif len(selected_products) > 5:
                st.html(render_empty_state("최대 5개까지 선택할 수 있어요"))
            else:
                st.session_state.last_result = evaluate_safety(
                    selected_products=selected_products,
                    housing=housing,
                    family=family,
                    has_pet=has_pet,
                    cleaning_type=cleaning_type,
                    label_discomfort=label_discomfort,
                )
                st.rerun()


if __name__ == "__main__":
    run_streamlit_app()
