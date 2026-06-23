# -*- coding: utf-8 -*-
"""피코 2 WH로 만드는 AI·IoT 9 프로젝트 — 한국어 교재 사이트 생성기

원전: Arm Education 「Raspberry Pi Pico W projects for schools」(With updates, 2025)
  ISBN 978-1-911531-46-3 · https://github.com/arm-university/RPi-Pico-projects-for-schools
  실제 교재 PDF(76쪽) 본문·코드·UN Global Goals 연계를 직접 읽고 반영했다.
각색: Raspberry Pi Pico 2 WH + Pimoroni Pico Explorer Base 기준으로 한국어화.
스타일: 2026-vibe-pico '바이브 피지컬 코딩' 디자인 시스템 계승.

흐름(원전 그대로): 상황 설정 → 성공 기준 → 핵심개념/따라하기 → 전체코드
                  → 테스트 → 도전 과제 → 마무리 생각.
"""
import html, os

BASE = os.path.dirname(os.path.abspath(__file__))
n_code = 0
n_prompt = 0

def load(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return f.read()

def esc(s):
    return html.escape(s, quote=True)

def code(file, label, fold=False):
    return {"type": "code", "lang": "python", "file": file, "label": label, "fold": fold}

# ---- UN 지속가능발전목표(Global Goals) 라벨 ----
GOALS = {
    3: "목표 3 · 건강과 웰빙", 6: "목표 6 · 깨끗한 물과 위생",
    7: "목표 7 · 깨끗한 에너지", 9: "목표 9 · 산업·혁신·인프라",
    11: "목표 11 · 지속가능한 도시", 13: "목표 13 · 기후 행동",
}

# ===================================================================
#  펌웨어 카드 + 준비물
# ===================================================================
FW_CARD = '''<div class="fw-card">
  <div class="fw-top">
    <div class="fw-info">
      <span class="fw-badge">🔌 처음 한 번만 — 펌웨어 설치</span>
      <h3 class="fw-title">Pimoroni MicroPython 펌웨어</h3>
      <p class="fw-meta">Raspberry Pi <b>Pico 2&nbsp;W&nbsp;/&nbsp;WH</b> 전용 · 이 교재는 <b>picographics·breakout 센서 라이브러리</b>가 필요하므로 <b>일반 MicroPython이 아니라 Pimoroni 빌드</b>를 설치해야 합니다.</p>
    </div>
    <a class="dl-btn" href="https://github.com/pimoroni/pimoroni-pico-rp2350/releases" target="_blank" rel="noopener">⬇&nbsp;&nbsp;Pimoroni 펌웨어 받기</a>
  </div>
  <div class="fw-steps-wrap">
    <div class="fw-steps-title">이렇게 설치해요 — 드래그 한 번이면 끝</div>
    <ol class="fw-steps">
      <li><b>BOOTSEL 버튼을 누른 채</b> 피코를 USB로 연결합니다. <span class="fw-dim">(버튼 먼저 누르고 꽂기)</span></li>
      <li><code>RP2350</code> 이라는 USB 드라이브가 나타나면 버튼에서 손을 뗍니다.</li>
      <li>릴리스에서 <b>pico 2 w / wireless</b> 이름이 붙은 <code>.uf2</code>를 <code>RP2350</code> 드라이브로 복사합니다.</li>
      <li>자동 재부팅되면 설치 완료 — Thonny에서 코드를 올릴 수 있어요.</li>
    </ol>
  </div>
  <p class="fw-note">⚠️ 일반 MicroPython <code>.uf2</code>를 설치하면 <code>import picographics</code>, <code>import breakout_bme68x</code> 등이 동작하지 않습니다. 반드시 <b>Pimoroni RP2350(Pico 2 W) 빌드</b>를 사용하세요. · 일부 센서(HuskyLens·VL53L1X·ICM20948)는 <b>별도 라이브러리 <code>.py</code></b>를 <a href="https://github.com/arm-university/RPi-Pico-projects-for-schools" target="_blank" rel="noopener">원전 GitHub</a>에서 받아 피코에 함께 올려야 합니다.</p>
</div>'''

HW_LIST = '''<div class="goals" style="background:#f7fbff;border-color:#d9e8fb">
  <div class="goals-t">🧰 팀별 준비물 (2인 1팀 기준)</div>
  <ul>
    <li><b>Raspberry Pi Pico 2 WH</b> — 헤더 납땜본이라 바로 꽂기만.</li>
    <li><b>Pimoroni Pico Explorer Base</b> — LCD·버튼(A·B·X·Y)·스피커·모터·브레드보드 일체형.</li>
    <li><b>BME688</b> 환경센서 (P2·P3·P4)</li>
    <li><b>HuskyLens</b> AI 카메라 (P8·P9) — <b>팀당 1대</b></li>
    <li><b>서보모터·부저·점퍼선</b> (P9)</li>
    <li><i>선택</i>: 포텐셔미터(P5), ICM20948 9축 IMU(P6), VL53L1X 거리센서(P7)</li>
  </ul>
  <p style="margin:8px 0 0;font-size:13px;color:#7b7872">구매처·가격·예산은 맨 아래 <b>부록 A</b> 참고.</p>
</div>'''

# 배선도 SVG: 공통 헬퍼 — 피코+Explorer에서 I2C 센서로 가는 연결
def wiring_svg(sensor_name, sensor_sub, accent):
    return f'''<div class="figure"><svg class="hw-svg" viewBox="0 0 720 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="피코 Explorer Base와 {esc(sensor_name)} I2C 연결도">
  <defs><marker id="aw{accent[1:]}" markerWidth="9" markerHeight="9" refX="6.5" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#b9bdcf"/></marker></defs>
  <rect x="34" y="46" width="300" height="118" rx="18" fill="#eef0ff" stroke="#c6ccf3"/>
  <text x="184" y="84" text-anchor="middle" font-size="12" fill="#6b78e8" font-weight="600">Raspberry Pi Pico 2 WH</text>
  <text x="184" y="108" text-anchor="middle" font-size="16" font-weight="800" fill="#2b2d3a">+ Pico Explorer Base</text>
  <text x="184" y="132" text-anchor="middle" font-size="11.5" fill="#8a8fb0">I2C 브레이크아웃 슬롯</text>
  <text x="322" y="98" text-anchor="end" font-size="11.5" font-weight="800" fill="#1f9d63">SDA·GP20</text>
  <circle cx="334" cy="94" r="6" fill="#fff" stroke="#1f9d63" stroke-width="2.5"/>
  <text x="322" y="140" text-anchor="end" font-size="11.5" font-weight="800" fill="#d4762a">SCL·GP21</text>
  <circle cx="334" cy="136" r="6" fill="#fff" stroke="#d4762a" stroke-width="2.5"/>
  <line x1="340" y1="94" x2="500" y2="94" stroke="#1f9d63" stroke-width="2.5" marker-end="url(#aw{accent[1:]})"/>
  <line x1="340" y1="136" x2="500" y2="136" stroke="#d4762a" stroke-width="2.5" marker-end="url(#aw{accent[1:]})"/>
  <text x="420" y="84" text-anchor="middle" font-size="10.5" fill="#8a8fa6" font-weight="600">I2C (2선)</text>
  <rect x="502" y="58" width="184" height="94" rx="16" fill="#fff" stroke="{accent}"/>
  <text x="594" y="98" text-anchor="middle" font-size="15" font-weight="800" fill="#2b2d3a">{esc(sensor_name)}</text>
  <text x="594" y="120" text-anchor="middle" font-size="11" fill="#8a8fa6">{esc(sensor_sub)}</text>
  <text x="34" y="190" font-size="10.5" fill="#a7adc0">● SDA=GP20(데이터) · SCL=GP21(클럭) · VCC·GND는 브레이크아웃이 자동 연결</text>
</svg></div>'''

# ===================================================================
#  아이템 렌더러
# ===================================================================
def render_item(it, accent):
    global n_code, n_prompt
    t = it["type"]
    if t == "text":   return f'<p class="prose">{it["html"]}</p>'
    if t == "raw":    return it["html"]
    if t == "linkbtn":
        return (f'<a class="linkbtn" href="{esc(it["href"])}" target="_blank" rel="noopener">'
                f'🔗 {esc(it["label"])}</a>')
    if t == "callout":
        ic = {"tip":"💡","warn":"⚠️","info":"ℹ️","key":"🔑"}.get(it["kind"], "💡")
        return (f'<div class="callout {it["kind"]}"><div class="callout-head">{ic} '
                f'{esc(it["title"])}</div><div class="callout-body">{it["html"]}</div></div>')
    if t == "check_list":
        lis = "".join(f'<li>{g}</li>' for g in it["items"])
        return f'<ul class="check-list">{lis}</ul>'
    if t == "concept":
        rows = "".join(f'<div class="concept"><div class="concept-t">{esc(c["t"])}</div>'
                       f'<div class="concept-d">{c["d"]}</div></div>' for c in it["items"])
        return f'<div class="concept-grid">{rows}</div>'
    if t == "steps":
        lis = "".join(f'<li><b>{esc(s["t"])}</b><span>{s["d"]}</span></li>' for s in it["items"])
        return f'<ol class="steps">{lis}</ol>'
    if t == "mistakes":
        rows = ""
        for m in it["items"]:
            rows += (f'<div class="mistake"><div class="m-sym">❌ {esc(m["sym"])}</div>'
                     f'<div class="m-row"><span class="m-tag">원인</span>{m["cause"]}</div>'
                     f'<div class="m-row"><span class="m-tag fix">해결</span>{m["fix"]}</div></div>')
        return f'<div class="mistakes">{rows}</div>'
    if t == "check":
        rows = "".join(f'<details class="qa"><summary>{c["q"]}</summary>'
                       f'<div class="qa-a">{c["a"]}</div></details>' for c in it["items"])
        return f'<div class="checks">{rows}</div>'
    if t == "dig":
        return (f'<details class="dig"><summary>🔬 더 알아보기 — {esc(it["title"])}</summary>'
                f'<div class="dig-body">{it["html"]}</div></details>')
    if t == "stretch":
        lis = "".join(f'<li>{g}</li>' for g in it["items"])
        return (f'<div class="stretch"><div class="stretch-t">🚀 도전 과제 (Stretch)</div><ul>{lis}</ul></div>')
    if t == "final":
        return (f'<div class="final"><div class="final-t">🌍 마무리 생각</div><p>{it["html"]}</p></div>')
    if t == "code":
        n_code += 1
        raw = (it["code"] if "code" in it else load(it["file"])).rstrip("\n")
        tag = it["lang"].upper()
        label = esc(it["label"]) if it.get("label") else "코드"
        block = (f'<div class="block code-block">'
                 f'<div class="block-head"><span class="block-label">{label}</span>'
                 f'<span class="lang-tag">{tag}</span>'
                 f'<button class="copy-btn" aria-label="복사">복사</button></div>'
                 f'<pre><code class="language-{it["lang"]}">{esc(raw)}</code></pre></div>')
        if it.get("fold"):
            lines = raw.count("\n") + 1
            return (f'<details class="codefold"><summary>{label} '
                    f'<span class="fold-hint">· {lines}줄 · 펼쳐서 복사</span></summary>{block}</details>')
        return block
    if t == "prompt":
        n_prompt += 1
        return (f'<div class="block prompt-block" style="--accent:{accent}">'
                f'<div class="block-head"><span class="prompt-ico">🤖</span>'
                f'<span class="block-label">{esc(it["label"])}</span>'
                f'<button class="copy-btn" aria-label="복사">복사</button></div>'
                f'<div class="prompt-body">{esc(it["text"])}</div></div>')
    return ""

def render():
    nav, main = [], []
    for c in CHAPTERS:
        nav.append(f'<div class="nav-ch"><a href="#{c["id"]}" class="nav-ch-link" '
                   f'data-target="{c["id"]}"><span class="nav-dot" '
                   f'style="background:{c["accent"]}"></span>{esc(c["num"])}. {esc(c["title"])}</a>'
                   f'<div class="nav-secs">')
        sec_html = []
        for si, s in enumerate(c["sections"]):
            sid = f'{c["id"]}-{si}'
            nav.append(f'<a href="#{sid}" class="nav-sec" data-target="{sid}">{esc(s["title"])}</a>')
            items_html = "".join(render_item(it, c["accent"]) for it in s["items"])
            sec_html.append(f'<section class="sec" id="{sid}">'
                            f'<h3 class="sec-title">{esc(s["title"])}</h3>{items_html}</section>')
        nav.append('</div></div>')

        intro = ''
        if c.get("gg"):
            badges = "".join(f'<span class="gg">🌍 {esc(GOALS[g])}</span>' for g in c["gg"])
            intro += f'<div class="gg-row">{badges}</div>'
        goals = "".join(f'<li>{g}</li>' for g in c.get("goals", []))
        if goals:
            intro += f'<div class="goals"><div class="goals-t">🎯 이 프로젝트를 마치면</div><ul>{goals}</ul></div>'
        if c.get("why"):
            intro += f'<div class="why"><div class="why-t">💡 상황 설정 (Setting the scene)</div><p>{c["why"]}</p></div>'

        main.append(
            f'<div class="chapter" id="{c["id"]}">'
            f'<div class="ch-head"><span class="ch-num" style="color:{c["accent"]}">{esc(c["num"])}</span>'
            f'<h2 class="ch-title"><span class="ch-bar" style="background:{c["accent"]}"></span>{esc(c["title"])}</h2>'
            f'<p class="ch-sub">{esc(c["subtitle"])}</p></div>'
            f'{intro}{c.get("extra","")}{"".join(sec_html)}</div>')

    out = TEMPLATE
    out = out.replace("/*NAV*/", "".join(nav))
    out = out.replace("/*MAIN*/", "".join(main))
    out = out.replace("/*NCODE*/", str(n_code))
    out = out.replace("/*NPROMPT*/", str(n_prompt))
    out = out.replace("/*NCH*/", str(len([c for c in CHAPTERS if c["id"].startswith("p")])))
    return out

# ===================================================================
#  콘텐츠 — 9개 프로젝트 (교재 충실판) + 시작하기 + 부록 A
# ===================================================================
CHAPTERS = [
  {"id":"start","num":"START","title":"시작하기 — 보드·펌웨어·도구","accent":"#5B6CF0",
   "subtitle":"Pico 2 WH + Pimoroni Explorer Base를 켜고 Thonny로 첫 코드를 올리기까지.",
   "goals":["피코 2 W에 Pimoroni 펌웨어를 설치한다.","Explorer Base의 버튼(A·B·X·Y)·LCD·I2C 핀을 안다.","Thonny로 코드를 업로드해 실행한다."],
   "why":"이 교재의 모든 센서·화면·AI 코드는 Pimoroni 라이브러리에 기댑니다. 첫 단추(펌웨어)를 정확히 끼우면 이후 9개 프로젝트가 막힘없이 흘러갑니다. 원전(Arm)도 “복사보다 직접 타이핑이 근육기억을 만든다”고 권합니다.",
   "extra": FW_CARD + HW_LIST,
   "sections":[
     {"title":"Explorer Base 한눈에","items":[
       {"type":"concept","items":[
         {"t":"버튼 A·B·X·Y","d":"각각 <code>GP12·GP13·GP14·GP15</code>. 풀업이라 누르면 0."},
         {"t":"LCD 240×240","d":"<code>DISPLAY_PICO_EXPLORER</code>로 접근. 영문·숫자 글꼴."},
         {"t":"I2C 센서","d":"<code>SDA=GP20, SCL=GP21</code>. BME688·IMU·ToF 모두 여기로."},
         {"t":"스피커·모터·GP0","d":"부저(audio=GP0)·모터 드라이버 내장, 외부 LED는 GP0."},
       ]},
       {"type":"callout","kind":"info","title":"피코 2 WH로 충분합니다 (원전도 인정)",
        "html":"원전(2025년판)은 “Pico 2/2 W로도 대부분 동작하지만 집필 시점엔 2350용 Pimoroni 라이브러리가 개발 중”이라 적었습니다. 2026년 현재 Pimoroni RP2350 빌드가 나와 <b>Pico 2 WH로 전 프로젝트 가능</b>합니다. 핀 배치는 Pico W와 동일."},
     ]},
     {"title":"이렇게 공부하세요 — 손 코딩 → 바이브 코딩","items":[
       {"type":"text","html":"이 교재는 원전(Arm)의 <b>깊이 이해하기</b>와, 우리 교재의 <b>바이브 코딩(AI로 확장하기)</b>을 한 흐름으로 잇습니다. 각 프로젝트는 단순 기능이 아니라 <b>'우리 주변의 문제를 데이터로 탐구'</b>하는 작은 프로젝트예요. 아래 네 걸음을 반복하면 '복붙'이 아니라 '내 것'이 됩니다."},
       {"type":"steps","items":[
         {"t":"① 왜 만드는지 이해하기","d":"각 프로젝트의 '상황 설정(Setting the scene)'과 🌍 Global Goal을 먼저 읽습니다 — 무엇을, 왜 푸는지."},
         {"t":"② 직접 타이핑하기","d":"전체 코드를 처음엔 복붙하지 말고 직접 쳐 보세요. 원전 말처럼 '근육기억'이 생깁니다(막히면 <b>복사</b> 버튼)."},
         {"t":"③ 스스로 점검하기","d":"'자주 하는 실수'와 '스스로 점검'으로 정말 이해했는지 확인합니다 — 독학으로도 막히지 않게."},
         {"t":"④ AI로 확장하기 (바이브 코딩)","d":"프로젝트마다 있는 🤖 '<b>AI 프롬프트</b>'를 복사해 Claude에게 주고, 내 아이디어로 코드를 키웁니다."},
       ]},
       {"type":"callout","kind":"key","title":"'직접 타이핑'과 '바이브 코딩'은 충돌이 아니라 순서예요",
        "html":"원전은 “복사보다 타이핑이 이해를 만든다”고 합니다. 우리는 거기에 “이해했으면 AI로 날개를 단다(바이브 코딩)”를 더합니다. <b>먼저 손으로 익히고(①②③), 그다음 AI로 확장(④)</b> — 이 순서가 이 교재의 핵심입니다."},
     ]},
   ]},

  # ---------- P1 ----------
  {"id":"p1","num":"PROJECT 1","title":"Getting Started — 입력·상태·출력","accent":"#E0568A",
   "gg":[11],
   "subtitle":"내장/외부 LED를 켜고, 버튼을 누르면 20초 켜졌다 꺼지는 '타이머 조명'을 만든다.",
   "goals":["대화형 셸과 .py 저장 실행의 차이를 안다.","상수(const)와 상태 변수로 시간을 센다.","스마트 조명으로 에너지 절약(목표 11)을 생각한다."],
   "why":"원전은 첫 장에서 “마이크로컨트롤러는 입력을 받아 계산하고 출력하는 작은 컴퓨터”라고 말합니다. LED 하나로 '입력→상태→출력'이라는 모든 프로그램의 골격을 익히고, 나아가 에너지 낭비를 줄이는 스마트 조명(지속가능한 도시, 목표 11)으로 연결합니다.",
   "sections":[
     {"title":"성공 기준 (Success criteria)","items":[
       {"type":"check_list","items":[
         "Pico W에 MicroPython을 올리고 대화형 셸에서 내장 LED를 켠다.",
         "저장한 .py 프로그램으로 LED를 깜빡여 '코드 재사용'을 확인한다.",
         "외부 LED를 버튼으로 켜고, 타이머로 자동으로 끈다.",
         "(심화) 트랜지스터로 외부 전원 LED를 구동해 저전력 회로를 만든다.",
       ]},
     ]},
     {"title":"핵심 개념","items":[
       {"type":"concept","items":[
         {"t":"PULL_UP(풀업)","d":"안 누르면 1, 누르면 0. 떠 있는 입력을 안정시킨다."},
         {"t":"상태 변수","d":"<code>countdown</code> 하나로 'LED를 몇 초 더 켤지' 기억."},
         {"t":"상수","d":"<code>ON·OFF</code>처럼 안 바뀌는 값. 가독성·메모리에 유리."},
       ]},
       {"type":"callout","kind":"key","title":"버튼은 '재충전' 스위치",
        "html":"누를 때마다 <code>countdown</code>을 20으로 되돌립니다. 켜진 동안 다시 누르면 시간이 연장돼요."},
     ]},
     {"title":"전체 코드","items":[
       code("snippets/p1_button_led.py","프로젝트 1 — 버튼으로 LED 20초 켜기"),
       {"type":"prompt","label":"AI 프롬프트 — 야간 조명으로 확장하기",
        "text":"Raspberry Pi Pico 2 W(MicroPython)용 코드야. 아래 '버튼 누르면 LED 20초 점등' 코드를 수정해서, 꺼지기 3초 전부터 LED를 깜빡여 '곧 꺼짐'을 알리고, 그때 버튼을 다시 누르면 타이머가 연장되게 해줘. 한글 주석을 달아줘.\n\n(여기에 위 코드 붙여넣기)"},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"callout","kind":"tip","title":"테스트","html":"스톱워치로 LED가 정말 20초 동안 켜져 있는지 재 보세요. 타이머는 오차가 쌓이기 쉽습니다."},
       {"type":"stretch","items":[
         "꺼지기 직전 LED를 깜빡여 다시 누를 기회를 준다.",
         "트랜지스터로 LED 3개를 외부 전원에 연결하고, 카운트다운 동안 하나씩 꺼 점점 어두워지게 한다.",
         "9V 전지로 LED 몇 개를 켤 수 있는지, 전지가 얼마나 가는지 조사한다.",
       ]},
       {"type":"final","html":"LED는 백열등보다 훨씬 효율적입니다(60W 백열등 ≈ 13W LED, 같은 밝기). 적게 쓰고 오래 가는 조명은 곧 <b>목표 11(지속가능한 도시)</b>로 가는 길입니다."},
       {"type":"check","items":[
         {"q":"왜 버튼을 안 눌렀는데 value()가 1인가요?","a":"풀업 저항이 핀을 평소 1(HIGH)로 끌어올리기 때문입니다. 누르면 GND와 연결돼 0이 됩니다."},
       ]},
     ]},
   ]},

  # ---------- P2 ----------
  {"id":"p2","num":"PROJECT 2","title":"Displaying Environment Data","accent":"#F59E0B",
   "gg":[13],
   "subtitle":"BME688로 온·습·기압·공기질을 읽어 LCD에 표시한다 — I2C와 화면 그리기.",
   "goals":["I2C로 센서와 통신한다.","센서의 여러 반환값을 튜플로 받는다.","PicoGraphics 펜으로 화면에 글자를 그린다."],
   "why":"실내 공기질(CO₂·미세먼지)은 집중력과 건강에 영향을 줍니다. 보이지 않는 공기를 숫자로 '측정'하고 화면에 '표시'하며, 기후 행동(목표 13)에 필요한 데이터 감각을 기릅니다.",
   "sections":[
     {"title":"성공 기준","items":[
       {"type":"check_list","items":[
         "Explorer의 LCD에 테스트 텍스트를 띄운다.",
         "BME688을 연결해 환경값을 셸에 출력한다.",
         "환경값을 LCD에 표시한다.",
         "공기질에 따라 기억력이 달라지는지 실험을 설계한다.",
       ]},
       {"type":"raw","html": wiring_svg("BME688", "온·습·기압·공기질 센서", "#F59E0B")},
     ]},
     {"title":"핵심 개념 & 코드","items":[
       {"type":"concept","items":[
         {"t":"I2C 주소","d":"센서마다 고유 번호. BME688은 보통 <code>0x76</code>."},
         {"t":"튜플 언패킹","d":"<code>t,h,p,gas,*_ = bme.read()</code> — 7개 중 앞 4개만."},
         {"t":"공기질=저항","d":"가스가 센서 표면과 반응해 저항(Ω)이 바뀝니다. 그게 공기질 값."},
       ]},
       {"type":"callout","kind":"warn","title":"LCD엔 한글이 안 나와요",
        "html":"내장 비트맵 글꼴은 영문·숫자만 지원합니다. 화면 라벨은 <code>Temp</code>처럼 영어로, 한글은 셸·주석에만 씁니다."},
       code("snippets/p2_sensor_display.py","프로젝트 2 — 환경값을 LCD에 표시"),
       {"type":"prompt","label":"AI 프롬프트 — 온도에 따라 화면색 바꾸기",
        "text":"Pico 2 W + Pimoroni PicoGraphics 코드야. 아래 BME688 표시 코드를 수정해서, 온도가 28도 이상이면 배경을 빨강, 18도 이하면 파랑, 그 사이는 검정으로 바꿔줘. display.create_pen / set_pen / clear 를 쓰고 한글 주석을 달아줘.\n\n(여기에 위 코드 붙여넣기)"},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"callout","kind":"tip","title":"테스트","html":"손으로 센서를 감싸 온도를, 입김으로 습도를, 오렌지 껍질로 가스값을 바꿔 보세요. '안정 범위'를 직접 정의해 봅니다."},
       {"type":"stretch","items":[
         "공기질이 기준 이하로 떨어지면 부저로 경고음을 낸다(BUZZER.set_tone).",
         "A 버튼을 누른 뒤부터의 평균 공기질을 계산해 기억력 게임 결과와 비교한다.",
         "30분마다 환기 알림을 울리고, 그 전후 집중도를 기록한다.",
       ]},
       {"type":"final","html":"Smart Citizen 같은 프로젝트는 전 세계 수천 개 센서로 환경을 측정해 정부에 압력을 넣습니다. 여러분이 만든 측정기도 <b>목표 13(기후 행동)</b>의 작은 한 점입니다."},
       {"type":"check","items":[
         {"q":"센서가 값 7개를 주는데 왜 4개만 받나요?","a":"<code>*_</code>가 나머지를 한 번에 받아 버립니다. 필요하면 변수명을 더 적어 꺼낼 수 있어요."},
         {"q":"기압이 101325처럼 너무 커요.","a":"BME는 Pa 단위입니다. 100으로 나누면 hPa가 됩니다(<code>pressure/100</code>)."},
       ]},
     ]},
   ]},

  # ---------- P3 ----------
  {"id":"p3","num":"PROJECT 3","title":"Analyzing Environment Data","accent":"#22C55E",
   "gg":[13],
   "subtitle":"피코로 CSV를 쌓고, PC의 Jupyter·Pandas로 그래프를 그린다 — 풀스택 데이터 과학.",
   "goals":["센서값을 CSV 파일로 저장한다.","피코의 파일을 PC로 내려받는다.","Pandas로 요약 통계와 추세 그래프를 만든다."],
   "why":"수집은 마이크로컨트롤러가, 분석은 PC가 — 이 둘을 잇는 순간 학생은 기후 모델을 만드는 데이터 과학자의 작업 흐름 전체를 경험합니다(목표 13).",
   "sections":[
     {"title":"성공 기준","items":[
       {"type":"check_list","items":[
         "데이터를 구조화해 파일에 기록한다.","피코의 데이터를 PC로 복사한다.",
         "Jupyter Notebook을 설치한다.","Jupyter에서 데이터 파일을 열어 탐색한다.",
       ]},
     ]},
     {"title":"1) 피코에서 데이터 쌓기","items":[
       code("snippets/p3_logger.py","프로젝트 3-A — 60초간 CSV로 기록"),
       {"type":"callout","kind":"tip","title":"파일 내려받기","html":"Thonny 파일 패널에서 피코의 <code>environment.csv</code>를 우클릭 → '이 컴퓨터에 저장'."},
     ]},
     {"title":"2) PC에서 분석하기","items":[
       {"type":"callout","kind":"warn","title":"이 코드는 피코가 아니라 PC에서!","html":"Pandas·Matplotlib는 피코에 없습니다. PC 파이썬에서 <code>pip install pandas matplotlib</code> 후 실행."},
       code("snippets/p3_analyze.py","프로젝트 3-B — Pandas로 요약·그래프"),
       {"type":"prompt","label":"AI 프롬프트 — 4개 센서 한 번에 그리기",
        "text":"environment.csv(열: count,temperature,pressure,humidity)를 Pandas로 읽어서, 온도·습도·기압을 한 Figure에 subplot 3개로 그려주는 파이썬 코드를 써줘. 각 그래프에 제목과 축 라벨을 달고 한글 주석을 붙여줘."},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"stretch","items":[
         "측정 시간을 10분(600줄)으로 늘려 추세를 본다.",
         "부엌·욕실·조용한 방에서 각각 수집해 변화를 비교한다.",
         "이동평균(rolling mean)으로 노이즈를 줄이고 추세선을 그린다.",
       ]},
       {"type":"final","html":"온도가 갑자기 튀는 지점은 보일러나 에어컨이 켜진 순간일 수 있습니다. 데이터로 가족에게 '문 닫기'를 설득하면 그게 <b>목표 13·7</b>의 실천입니다."},
       {"type":"check","items":[
         {"q":"평균 온도는 어떻게 보나요?","a":"<code>df.describe()</code>의 temperature 'mean' 행, 또는 <code>df['temperature'].mean()</code>."},
         {"q":"왜 분석은 피코가 아니라 PC에서 하나요?","a":"Pandas·Matplotlib는 피코에 없습니다. 수집은 피코, 분석은 PC — 이게 데이터 과학의 기본 흐름이에요."},
       ]},
     ]},
   ]},

  # ---------- P4 ----------
  {"id":"p4","num":"PROJECT 4","title":'The "I" in IoT — 인터넷 연결',"accent":"#3B82F6",
   "gg":[13,7],
   "subtitle":"피코 2 W가 와이파이에 붙어 인터넷 데이터를 받고(기초), 클라우드로 센서값을 올린다(심화).",
   "goals":["피코 2 W를 와이파이에 연결한다.","HTTP GET으로 데이터를 받는다.","ThingSpeak 같은 클라우드로 데이터를 올려 그래프로 본다."],
   "why":"우리 센서 데이터에 인터넷의 공개 데이터를 더하면 프로젝트의 폭이 폭발합니다. 그 출발은 '요청과 응답'. 교통량 많은 곳의 오염을 모니터해 지자체에 알리는 일(목표 13·7)도 여기서 시작됩니다.",
   "sections":[
     {"title":"성공 기준","items":[
       {"type":"check_list","items":[
         "피코를 인터넷에 연결한다.","ThingSpeak 엔드포인트(채널)를 만든다.",
         "BME688 데이터를 전송 형식으로 가공한다.","클라우드에 올려 웹에서 시각화한다.",
       ]},
     ]},
     {"title":"기초 — 연결과 요청","items":[
       {"type":"concept","items":[
         {"t":"STA 모드","d":"피코가 공유기에 접속하는 단말이 되는 모드."},
         {"t":"HTTP GET","d":"'이 주소의 데이터를 주세요'라는 기본 요청."},
         {"t":"JSON","d":"인터넷 데이터 표준 형식. 파이썬 딕셔너리처럼 다룬다."},
       ]},
       {"type":"callout","kind":"warn","title":"SSID·비밀번호와 2.4GHz","html":"코드 위쪽 <code>SSID</code>/<code>PASSWORD</code>를 본인 것으로 바꾸고, 피코 W는 <b>2.4GHz만</b> 지원하니 그 대역에 연결하세요. 연결 성공 시 내장 LED가 켜집니다."},
       code("snippets/p4_wifi.py","프로젝트 4 — 와이파이 접속 + 시각 API"),
     ]},
     {"title":"심화 · 도전 · 마무리","items":[
       {"type":"dig","title":"ThingSpeak로 센서값 올리기(원전 본문)",
        "html":"원전은 ThingSpeak(무료 IoT 플랫폼)에 채널을 만들고, BME688 값을 <code>urequests.get(\"...update?api_key=...&field1=temp&...\")</code> 형태의 URL로 올린 뒤 웹에서 자동 그래프로 봅니다. MATLAB으로 추세선·이상치까지 분석합니다. 계정·API 키만 발급받으면 위 와이파이 코드에 전송 URL 한 줄을 더해 완성됩니다."},
       {"type":"prompt","label":"AI 프롬프트 — ThingSpeak 업로더 만들기",
        "text":"Pico 2 W(MicroPython) 코드를 써줘. 와이파이에 접속한 뒤, BME688에서 읽은 temperature/pressure/humidity/gas 값을 ThingSpeak 채널에 urequests로 15초마다 업로드해줘. THINGSPEAK_API_KEY 변수로 키를 받고, 업로드 성공/실패를 LCD에 표시하고, 한글 주석을 달아줘."},
       {"type":"stretch","items":[
         "주차장·도로변 등 오염이 다른 곳의 데이터를 모아 비교한다.",
         "ThingSpeak의 MATLAB 분석으로 야간 온도 추세선을 그린다.",
       ]},
       {"type":"final","html":"크라우드소싱한 대기 측정값은 정부가 오염을 줄이도록 압박할 수 있습니다(목표 13·7). 누가 이 데이터에 관심을 가질지 생각해 보세요."},
       {"type":"check","items":[
         {"q":"연결은 됐는데 응답에서 멈춰요.","a":"API 주소를 브라우저로 먼저 열어 확인하고, <code>response.close()</code>로 꼭 닫으세요. 피코는 메모리가 작습니다."},
         {"q":"왜 https가 아니라 http 주소를 쓰나요?","a":"피코 W는 HTTPS를 기본 지원하지 않아 http 엔드포인트를 씁니다."},
       ]},
     ]},
   ]},

  # ---------- P5 ----------
  {"id":"p5","num":"PROJECT 5","title":"Data Science for Well-Being","accent":"#8B5CF6",
   "gg":[3],
   "subtitle":"포텐셔미터+버튼+유한상태기계(FSM)로 'SNS 사용시간'을 기록하고 Jupyter로 분석한다.",
   "goals":["디지털(버튼)·아날로그(포텐셔미터) 입력을 함께 다룬다.","유한상태기계로 흐름을 모델링한다.","내 데이터를 모아 분석하고 웰빙(목표 3)을 돌아본다."],
   "why":"SNS는 즐겁지만 과사용은 불안·우울로 이어질 수 있습니다(청소년 평균 9시간/일). 내 사용을 직접 '측정·기록·분석'하며 건강과 웰빙(목표 3)을 데이터로 관리합니다.",
   "sections":[
     {"title":"성공 기준","items":[
       {"type":"check_list","items":[
         "버튼 입력과 아날로그(포텐셔미터) 데이터를 읽는다.",
         "아날로그 값을 의미 있는 범위로 매핑한다.",
         "유한상태기계를 코드로 구현한다.",
         "데이터를 모아 Jupyter에서 그래프·정렬·검색으로 결론을 낸다.",
       ]},
     ]},
     {"title":"개념 — 유한상태기계(FSM)","items":[
       {"type":"raw","html":'''<div class="figure"><svg class="hw-svg" viewBox="0 0 720 168" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="유한상태기계를 자판기에 비유한 그림: 동전 기다림, 동전 있음, 음료 배출 세 상태">
  <defs><marker id="fsmA" markerWidth="9" markerHeight="9" refX="6.5" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#8b5cf6"/></marker></defs>
  <rect x="24" y="46" width="180" height="62" rx="14" fill="#f3eefe" stroke="#cdbcf5"/>
  <text x="114" y="74" text-anchor="middle" font-size="14" font-weight="800" fill="#5b3aa8">동전 기다림</text>
  <text x="114" y="94" text-anchor="middle" font-size="11" fill="#8a7bbf">START</text>
  <rect x="270" y="46" width="180" height="62" rx="14" fill="#f3eefe" stroke="#cdbcf5"/>
  <text x="360" y="74" text-anchor="middle" font-size="14" font-weight="800" fill="#5b3aa8">동전 있음</text>
  <text x="360" y="94" text-anchor="middle" font-size="11" fill="#8a7bbf">WAITING</text>
  <rect x="516" y="46" width="180" height="62" rx="14" fill="#f3eefe" stroke="#cdbcf5"/>
  <text x="606" y="74" text-anchor="middle" font-size="14" font-weight="800" fill="#5b3aa8">음료 배출</text>
  <text x="606" y="94" text-anchor="middle" font-size="11" fill="#8a7bbf">ENTERING</text>
  <line x1="204" y1="64" x2="270" y2="64" stroke="#8b5cf6" stroke-width="2.5" marker-end="url(#fsmA)"/>
  <text x="237" y="40" text-anchor="middle" font-size="10.5" fill="#6d28d9" font-weight="700">동전 투입</text>
  <line x1="450" y1="64" x2="516" y2="64" stroke="#8b5cf6" stroke-width="2.5" marker-end="url(#fsmA)"/>
  <text x="483" y="40" text-anchor="middle" font-size="10.5" fill="#6d28d9" font-weight="700">버튼 누름</text>
  <path d="M606 108 q0 40 -246 40 q-246 0 -246 -40" fill="none" stroke="#b9a8e8" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#fsmA)"/>
  <text x="360" y="156" text-anchor="middle" font-size="10.5" fill="#9a8bc7" font-weight="700">배출 끝 → 처음으로</text>
</svg><p class="prose" style="margin:6px 0 0;font-size:13px;color:#7b7872">💡 <b>FSM은 자판기와 같아요.</b> 한 번에 '한 상태'에만 있고, <b>정해진 사건</b>(동전·버튼)으로만 다음 상태로 넘어갑니다. 우리 프로젝트도 똑같이 START→WAITING→ENTERING으로만 움직여요.</p></div>'''},
       {"type":"dig","title":"상태도(state diagram)",
        "html":"<b>START</b> →(Y 누름)→ <b>WAITING</b> →(15분 경과)→ <b>ENTERING</b> →(Y 누름·저장)→ <b>WAITING</b>. 세 상태가 화살표(전이)로 이어지고, 각 화살표의 '조건'이 곧 <code>if</code> 문이 됩니다."},
       {"type":"concept","items":[
         {"t":"아날로그/ADC","d":"포텐셔미터는 연속값 → <code>ADC(Pin(26))</code>로 0~65535 읽기."},
         {"t":"map_value","d":"0~65535를 0~15(분)로 변환하는 직접 만든 함수."},
         {"t":"버튼=SNS","d":"A·B·X로 YouTube·Facebook·Pinterest를 토글."},
       ]},
     ]},
     {"title":"코드 — 골격 먼저, 그다음 완성","items":[
       {"type":"callout","kind":"key","title":"정답을 먼저 보지 마세요",
        "html":"원전의 핵심 교수법입니다. 아래 <b>골격의 주석을 직접 코드로</b> 채워 보고, 막히면 완성본과 비교하세요."},
       code("snippets/p5_fsm_skeleton.py","프로젝트 5-A — FSM 골격(빈칸 채우기)"),
       code("snippets/p5_fsm_full.py","프로젝트 5-B — SNS 사용시간 모니터(완성본)","fold"),
       {"type":"prompt","label":"AI 프롬프트 — SNS 항목 바꾸기",
        "text":"아래는 Pico Explorer + Pimoroni MicroPython으로 만든 'SNS 사용시간 모니터' FSM 코드야. social_media 목록을 우리 반이 실제로 쓰는 앱 3개(예: 유튜브·인스타·카톡)로 바꾸고, 한 항목을 더 추가(버튼 Y 대신 화면 길게 누르기 등)하는 방법을 알려줘. 한글 주석 포함.\n\n(여기에 완성본 코드 붙여넣기)"},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"callout","kind":"tip","title":"테스트","html":"15분이 길면 <code>MAXCOUNTER</code>를 몇 초로 줄여 흐름을 빠르게 검증하세요."},
       {"type":"stretch","items":[
         "15분마다 부저로 '기록할 시간' 알림을 준다.",
         "각 앱별로 사용시간을 따로 입력받는다.",
         "기분(좋음/보통/나쁨)을 함께 저장해 사용시간과 상관을 본다.",
       ]},
       {"type":"final","html":"테스트 데이터는 쉬는 날 수집돼 사용량이 높게 나왔습니다. 결론을 보고 스스로 조절하는 것 — 그게 <b>목표 3(건강과 웰빙)</b>의 실천입니다. 덤으로 포텐셔미터는 낡은 장난감에서 떼어 쓸 수 있어요(전자폐기물 줄이기)."},
       {"type":"check","items":[
         {"q":"포텐셔미터 값이 0~65535인데 왜 0~15로 바꾸나요?","a":"사람이 읽기 쉬운 '분' 단위로 매핑하려고요. <code>map_value</code>가 범위를 바꿔 줍니다."},
         {"q":"버튼을 한 번 눌렀는데 여러 번 토글돼요.","a":"루프가 너무 빨라 같은 누름을 여러 번 읽습니다. <code>sleep</code>으로 잠깐 쉬거나 '뗄 때까지 대기'를 넣으세요."},
       ]},
     ]},
   ]},

  # ---------- P6 ----------
  {"id":"p6","num":"PROJECT 6","title":"Accessing Data Remotely","accent":"#14B8A6",
   "gg":[6],
   "subtitle":"9축 IMU로 움직임을 감지하고, SD카드 저장·HTTP 서버로 원격에서 데이터를 본다.",
   "goals":["가속도계(ICM20948)를 직접 만든 클래스로 다룬다.","움직임 이벤트를 감지한다.","원격 접근(물 절약 모니터)의 아이디어를 이해한다."],
   "why":"물 부족은 전 세계의 문제입니다(변기 하나가 하루 35갤런!). 가속도계로 '물 내림'을 감지·기록하고 원격으로 확인해 물을 아끼는 법(목표 6)을 다룹니다.",
   "sections":[
     {"title":"성공 기준 · 배선","items":[
       {"type":"check_list","items":[
         "가속도계를 I2C로 연결해 읽는다.","시간에 따른 평균을 계산한다.",
         "데이터를 SD카드(SPI)에 저장한다.","HTTP로 데이터를 서빙해 Jupyter로 읽는다.",
       ]},
       {"type":"raw","html": wiring_svg("ICM20948", "9축 가속도·자이로 (주소 0x68)", "#14B8A6")},
     ]},
     {"title":"핵심 — 직접 만든 센서 클래스","items":[
       {"type":"callout","kind":"info","title":"왜 클래스를 직접 만드나요?",
        "html":"원전 그대로입니다. 이 센서의 Pimoroni 라이브러리가 피코에서 지원되지 않아, <b>레지스터를 직접 읽고 쓰는 클래스</b>를 만듭니다. WHO_AM_I(0x00)가 <code>0xEA</code>면 정상 연결, 가속도는 16384로 나눠 g 단위로 바꿉니다."},
       code("snippets/p6_imu.py","프로젝트 6 — ICM20948 클래스 + 움직임 감지","fold"),
       {"type":"prompt","label":"AI 프롬프트 — 물 내림 카운터",
        "text":"아래는 Pico 2 W에서 ICM20948 가속도계를 레지스터로 읽는 코드야. 가속도 크기가 1.0g에서 0.3 이상 벗어나는 '흔들림'을 한 번의 이벤트로 세서, 하루 동안 몇 번 발생했는지 카운트하고 1분에 한 번 셸에 출력하는 코드로 확장해줘. 한글 주석 포함.\n\n(여기에 위 코드 붙여넣기)"},
     ]},
     {"title":"심화 · 도전 · 마무리","items":[
       {"type":"dig","title":"원격 접근의 전체 그림(원전 본문)",
        "html":"원전은 ① 가속도계로 이벤트 감지 → ② <code>SDCard</code>(SPI: SCK18·MOSI19·MISO16·CS5)에 누적 저장 → ③ <code>socket</code>으로 간단한 HTTP 서버를 띄워, 브라우저나 Jupyter에서 <code>/data</code>로 접속하면 CSV를 돌려주는 구조입니다. FSM(READY/COUNTING/SAVING)과 <code>try/except</code>로 안정성을 확보합니다."},
       {"type":"stretch","items":[
         "이벤트마다 SD카드에 시각과 함께 기록한다.",
         "HTTP 서버를 띄워 폰·노트북에서 실시간으로 횟수를 확인한다.",
         "하루 물 사용량을 추정해 절약 목표를 세운다.",
       ]},
       {"type":"final","html":"아는 것이 힘입니다. 사용을 '보이게' 만들면 줄일 수 있고, 그것이 곧 <b>목표 6(깨끗한 물과 위생)</b>입니다."},
       {"type":"check","items":[
         {"q":"WHO_AM_I가 0xEA가 아니면요?","a":"배선과 주소(0x68)를 확인하세요. 다른 IMU이거나 연결 불량일 수 있습니다."},
         {"q":"가속도를 왜 16384로 나누나요?","a":"기본 ±2g 범위에서 raw 값을 g 단위로 환산하는 배율입니다."},
       ]},
     ]},
   ]},

  # ---------- P7 ----------
  {"id":"p7","num":"PROJECT 7","title":"Experimenting With Physics","accent":"#06B6D4",
   "gg":[9],
   "subtitle":"ToF 레이저(VL53L1X)로 낙하산의 낙하를 측정하고 FSM으로 자동 기록한다.",
   "goals":["ToF 센서의 원리(빛의 왕복시간)를 안다.","FSM(READY/COUNTING/SAVING)으로 측정을 자동화한다.","측정으로 더 효율적인 산업·혁신(목표 9)을 생각한다."],
   "why":"낭비를 줄이는 또 다른 길은 '처음부터 잘 만드는 것'입니다. 효율을 정밀하게 측정하는 일 — 전투기 공기저항부터 빵 반죽의 부풀기까지 — 이 산업 혁신(목표 9)을 이끕니다. 자율주행의 LiDAR도 ToF입니다.",
   "sections":[
     {"title":"성공 기준 · 배선","items":[
       {"type":"check_list","items":[
         "ToF 센서를 연결해 거리를 잰다.","GPIO 버튼으로 측정을 시작한다.",
         "FSM으로 상태를 전이한다.","각 실험을 개별 파일로 기록한다.",
       ]},
       {"type":"raw","html": wiring_svg("VL53L1X", "ToF 레이저 거리센서 (4cm~4m)", "#06B6D4")},
     ]},
     {"title":"핵심 개념 & 코드","items":[
       {"type":"concept","items":[
         {"t":"ToF","d":"빛이 물체까지 왕복한 시간 × 빛의 속도 ÷ 2 = 거리."},
         {"t":"READY/COUNTING/SAVING","d":"버튼으로 시작→거리 기록→10mm 이하면 착지로 보고 저장."},
       ]},
       {"type":"callout","kind":"info","title":"라이브러리·필름 주의","html":"<code>vl53l1x.py</code>를 피코에 올린 뒤 실행하세요(원전 GitHub 포함). 센서 앞 보호필름을 떼지 않으면 측정이 이상하게 나옵니다."},
       code("snippets/p7_tof.py","프로젝트 7 — ToF로 거리 측정 + 막대 시각화"),
       {"type":"prompt","label":"AI 프롬프트 — 낙하 자동 기록기",
        "text":"Pico 2 W + VL53L1X(from vl53l1x import VL53L1X) 코드를 써줘. 버튼(GP12)을 누르면 측정을 시작해 거리를 ms 타임스탬프와 함께 리스트에 모으고, 거리가 10mm 이하가 되면(착지) 0.csv, 1.csv ... 처럼 번호를 늘려가며 SD/플래시에 저장하는 FSM(READY/COUNTING/SAVING) 코드로 만들어줘. 한글 주석 포함."},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"stretch","items":[
         "낙하 데이터를 와이파이로 Jupyter에 자동 서빙한다.",
         "각 낙하의 평균 속도를 피코가 직접 계산해 CSV 끝에 덧붙인다.",
         "낙하산 재질·크기·무게를 바꿔 항력계수를 추정한다.",
       ]},
       {"type":"final","html":"저가 센서로 정밀 측정이 가능해지면 제조 전반의 비용과 낭비가 줄어듭니다. 이것이 <b>목표 9(산업·혁신·인프라)</b>로 가는 한 걸음입니다."},
       {"type":"mistakes","items":[
         {"sym":"거리가 엉뚱하게 나와요","cause":"센서 앞 보호필름을 안 뗐다.","fix":"운송용 보호필름을 떼고 다시 측정하세요."},
       ]},
       {"type":"check","items":[
         {"q":"ranging 모드 1·2·3 차이는?","a":"1=단거리(빠르고 정확), 2=중거리, 3=장거리. 측정 거리에 맞게 고릅니다."},
       ]},
     ]},
   ]},

  # ---------- P8 ----------
  {"id":"p8","num":"PROJECT 8","title":"Security Starts at Home — 온디바이스 AI","accent":"#EF4444",
   "gg":[9],
   "subtitle":"HuskyLens로 클라우드 없이 얼굴을 인식하고, 낯선 사람을 폰으로 알린다(IFTTT).",
   "goals":["AI 카메라로 얼굴을 학습·인식한다.","ID 0(미등록)과 등록 얼굴을 구분한다(분류).","IFTTT 웹훅으로 폰 알림을 보낸다."],
   "why":"물리적 침입은 가장 흔히 간과되는 보안 위협입니다(2020년 미국서 10억+ 개인정보 유출). 손바닥만 한 카메라가 '직접' 판단하는 엣지 AI로, 분류와 임계값이라는 AI 기본기를 익히고 머신러닝으로 인프라를 혁신합니다(목표 9).",
   "sections":[
     {"title":"성공 기준 · 준비(2인 1팀)","items":[
       {"type":"check_list","items":[
         "HuskyLens를 연결해 동작을 확인한다(knock).",
         "여러 얼굴을 학습시켜 ID를 부여한다.",
         "낯선 얼굴을 감지해 SD카드에 기록한다.",
         "IFTTT로 폰에 알림을 보낸다.",
       ]},
       {"type":"callout","kind":"tip","title":"역할을 나누면 쉬워요",
        "html":"한 명은 Thonny <b>코드 담당</b>, 한 명은 HuskyLens 본체 버튼으로 <b>얼굴 학습 담당</b>. [Face Recognition]→[Learn Multiple]로 우리 팀 얼굴을 ID 1·2로 학습하면 기기에 저장돼 재사용됩니다."},
       {"type":"callout","kind":"warn","title":"연결·라이브러리 (책 그대로)",
        "html":"HuskyLens 4핀: <b>빨강→3V, 검정→GND, 초록→GP2, 파랑→GP3</b>(Pico Explorer). 프로토콜을 <b>I2C</b>로 설정하고, <code>huskylensPythonLibrary.py</code>를 원전 GitHub에서 받아 피코에 올린 뒤 실행하세요."},
     ]},
     {"title":"전체 코드 (책의 실제 API)","items":[
       {"type":"concept","items":[
         {"t":"knock 테스트","d":"<code>command_request_knock()</code> 이 “Knock knock”을 돌려주면 연결 OK."},
         {"t":"얼굴 리스트","d":"<code>command_request()</code> → 얼굴마다 5원소 리스트. <b>비면 얼굴 없음</b>."},
         {"t":"ID = face[4]","d":"5번째 원소가 ID. <b>0=미등록</b>, 1·2…=학습된 얼굴."},
       ]},
       code("snippets/p8_huskylens.py","프로젝트 8 — 얼굴 인식(기본)"),
       code("snippets/p8_alert.py","프로젝트 8(심화) — 낯선 사람 5초 경보","fold"),
       {"type":"prompt","label":"AI 프롬프트 — 폰 알림(IFTTT) 붙이기",
        "text":"아래는 Pico 2 W + huskylensPythonLibrary로 만든 얼굴 인식 코드야. 미등록 얼굴(face[4]==0)이 5초 이상 지속되면, IFTTT Webhooks(https://maker.ifttt.com/trigger/Unknown_Visitor/with/key/KEY)로 urequests.get을 보내 폰 알림을 트리거하도록 확장해줘. 와이파이 접속 코드도 포함하고 한글 주석을 달아줘.\n\n(여기에 위 코드 붙여넣기)"},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"mistakes","items":[
         {"sym":"등록한 사람도 ID 0으로 나와요","cause":"학습이 부족하거나 조명이 어둡다.","fix":"밝은 곳에서 정면으로 다시 학습. HuskyLens 화면에 ID 라벨이 떠야 정상."},
         {"sym":"연결이 안 돼요","cause":"프로토콜이 AutoDetect로 되어 있다.","fix":"General Settings에서 Protocol을 <b>I2C</b>로 바꾸고 저장."},
       ]},
       {"type":"stretch","items":[
         "한 화면에 여러 얼굴이 있을 때의 처리 규칙을 직접 설계한다.",
         "IFTTT 알림에 타임스탬프와 메시지를 함께 담는다.",
         "Pico Explorer 버튼을 누르면 새 얼굴을 학습하도록 만든다(라이브러리의 learn 명령).",
       ]},
       {"type":"final","html":"마이크로컨트롤러가 AI를 직접 돌리는 시대입니다. 얼굴 인식의 <b>윤리적 쟁점</b>(사생활·오인식·편향)도 함께 토론해 보세요. 좋은 쪽으로 쓰면 <b>목표 9</b>의 혁신이 됩니다."},
       {"type":"check","items":[
         {"q":"command_request()가 빈 리스트면?","a":"화면에 인식된 얼굴이 없다는 뜻입니다."},
         {"q":"왜 face[4]가 ID인가요?","a":"각 얼굴은 값 5개(위치 4개+ID)이고, 5번째(index 4)가 ID입니다. 0=미등록, 1·2…=학습된 얼굴."},
       ]},
     ]},
   ]},

  # ---------- P9 ----------
  {"id":"p9","num":"PROJECT 9","title":"Bringing It All Together — 캡스톤","accent":"#D97706",
   "gg":[9],
   "subtitle":"'새 vs 다람쥐' 문제를 분해하고 FSM으로 설계해, 9개 프로젝트를 하나의 작품으로.",
   "goals":["복잡한 문제를 하위 문제로 분해한다.","FSM으로 전체 시스템을 설계한다.","센서·AI·구동을 하나로 결합한다."],
   "why":"흩어져 배운 것을 '하나의 문제'로 묶는 캡스톤입니다. 새에게는 먹이를 주되 다람쥐는 막는 자동 모이통 — 문제 분해와 FSM 설계라는 컴퓨팅 사고로, 진짜 혁신(목표 9)을 경험합니다.",
   "sections":[
     {"title":"성공 기준 · 문제 분해","items":[
       {"type":"check_list","items":[
         "문제를 하위 문제로 분해한다(먹이 주기 / 다람쥐 막기 / 먹이 보충).",
         "각 하위 문제를 풀 하드웨어를 고른다.",
         "전체 해법을 설계하고 만든다.",
       ]},
       {"type":"concept","items":[
         {"t":"감지","d":"HuskyLens 물체 인식: 새(ID1) vs 다람쥐(ID2)."},
         {"t":"먹이","d":"서보로 모이통 뚜껑을 열고 닫기."},
         {"t":"쫓기","d":"부저로 큰 소리를 내 다람쥐 쫓기."},
         {"t":"보충","d":"ToF로 먹이통이 비었는지 거리로 감지."},
       ]},
       {"type":"callout","kind":"key","title":"원전은 코드를 일부러 비워둡니다",
        "html":"마지막 장은 정답 코드를 주지 않고 <b>설계(분해+FSM)</b>만 제시합니다. 아래는 그 설계를 코드로 옮긴 '한 가지 예시'예요. 여러분만의 방식으로 바꿔 보세요."},
     ]},
     {"title":"부품 다루기 — 서보","items":[
       code("snippets/p9_servo.py","프로젝트 9-A — 서보 각도 제어"),
       {"type":"callout","kind":"info","title":"작은 정정","html":"원전 서보 코드는 <code>duty_u16()</code>에 ns값을 넣는 실수가 있어요. 여기선 <code>duty_ns()</code>로 통일해 정확하게 동작합니다."},
     ]},
     {"title":"캡스톤 — 하나로 합치기","items":[
       {"type":"dig","title":"FSM 설계(원전 상태도)",
        "html":"<b>idle</b>에서 새가 보이면 → <b>bird detected</b> → <b>feeding</b>(서보 열기) → 시간이 지나면 idle. 다람쥐가 보이면 → <b>squirrel detected</b> → <b>scaring</b>(부저) → idle. ToF가 '빈 통'을 알리면 → <b>out of food</b> → 알림. 감지→판단→행동의 완결 루프입니다."},
       code("snippets/p9_capstone.py","프로젝트 9-B — AI 새 모이통(캡스톤 예시)","fold"),
       {"type":"prompt","label":"AI 프롬프트 — 먹이 부족 알림 더하기",
        "text":"아래는 Pico 2 W에서 HuskyLens(새=ID1/다람쥐=ID2)로 서보·부저를 제어하는 'AI 모이통' FSM 코드야. VL53L1X ToF 센서를 추가해서, 먹이통 거리(빈 통일수록 멀어짐)가 임계값을 넘으면 'OUT_OF_FOOD' 상태로 가서 와이파이로 IFTTT 알림을 보내도록 확장해줘. 한글 주석 포함.\n\n(여기에 캡스톤 코드 붙여넣기)"},
       {"type":"callout","kind":"tip","title":"몸체는 재활용으로",
        "html":"원전처럼 페트병 윗부분(깔때기)과 골판지 뚜껑, 글루건·테이프면 충분합니다. 전자폐기물을 줄이는 것도 설계의 일부예요."},
     ]},
     {"title":"테스트 · 도전 · 마무리","items":[
       {"type":"stretch","items":[
         "새·다람쥐 감지 시각을 SD카드/CSV에 기록해 Jupyter로 방문 습관을 분석한다.",
         "고해상도 카메라로 어떤 새가 오는지 종을 식별한다.",
         "웹 서버를 띄워 '먹이 얼마 남았는지'를 실시간으로 본다.",
       ]},
       {"type":"final","html":"이 책은 기술로 '좋은 영향'을 주는 법을 보여줬습니다. 낭비(특히 전자폐기물)를 줄이고, 틀을 벗어난 발상으로 문제를 푸는 것 — 그것이 <b>목표 9</b>를 향해 산업과 인프라를 혁신하면서 지구를 지키는 길입니다."},
       {"type":"check","items":[
         {"q":"왜 책은 캡스톤 코드를 안 주나요?","a":"문제 분해와 FSM 설계를 스스로 해보라는 의도예요. 우리 코드는 '한 예시'일 뿐, 마음껏 바꿔도 됩니다."},
         {"q":"서보가 덜/더 닫혀요.","a":"<code>duty_ns</code> 값(1000000~2000000)을 실제 뚜껑 구조에 맞게 조절하세요."},
       ]},
     ]},
   ]},

  # ---------- 부록 A ----------
  {"id":"apxa","num":"부록 A","title":"구매처·예산 (국내 기준)","accent":"#7b7872",
   "subtitle":"이 교재의 부품을 한국에서 어디서, 얼마에 사는지 — 15팀(2인 1팀) 기준 예산까지.",
   "why":"교구는 '구할 수 있어야' 수업이 됩니다. 핵심 부품은 모두 국내(디바이스마트·아이씨뱅큐·엘레파츠)에서 조달 가능하며, 일부 Pimoroni 전용 센서만 대체가 필요합니다.",
   "sections":[
     {"title":"부품별 구매처","items":[
       {"type":"raw","html":'''<div class="proc-wrap"><table class="proc">
<thead><tr><th>부품</th><th>쓰는 곳</th><th>국내 구매</th><th>가격(대략)</th></tr></thead>
<tbody>
<tr><td><b>Raspberry Pi Pico 2 WH</b></td><td>전 프로젝트</td><td><a class="ilink" href="https://www.devicemart.co.kr/" target="_blank" rel="noopener">디바이스마트·엘레파츠</a></td><td>9,000~12,000원</td></tr>
<tr><td><b>Pico Explorer Base</b> (PIM550)</td><td>기본 무대</td><td><a class="ilink" href="https://www.devicemart.co.kr/goods/view?no=13226883" target="_blank" rel="noopener">디바이스마트</a></td><td>4만~5만원대</td></tr>
<tr><td><b>BME688</b> 환경센서</td><td>P2·P3·P4</td><td><a class="ilink" href="https://www.devicemart.co.kr/goods/view?no=13923765" target="_blank" rel="noopener">디바이스마트</a></td><td>2만~3만원대</td></tr>
<tr><td><b>HuskyLens</b> AI 카메라</td><td>P8·P9</td><td><a class="ilink" href="https://www.icbanq.com/P010372732" target="_blank" rel="noopener">아이씨뱅큐·11번가</a></td><td>약 78,000원</td></tr>
<tr><td><b>서보모터(SG90)</b>·부저·점퍼선</td><td>P9</td><td>디바이스마트·아무 곳</td><td>3,000~5,000원</td></tr>
<tr><td>포텐셔미터(10k) <span class="opt">(선택)</span></td><td>P5</td><td>디바이스마트·엘레파츠</td><td>500~1,000원</td></tr>
<tr><td>VL53L1X 거리센서 <span class="opt">(선택)</span></td><td>P7</td><td><a class="ilink" href="https://www.eleparts.co.kr/goods/brand?brand_code=7919" target="_blank" rel="noopener">엘레파츠 Pimoroni관</a> / 일반 호환모듈</td><td>5,000~2만원</td></tr>
<tr><td>ICM20948 9축 IMU <span class="opt">(선택)</span></td><td>P6</td><td>엘레파츠 / 일반 호환모듈</td><td>1.5만~2.5만원</td></tr>
</tbody></table></div>'''},
       {"type":"callout","kind":"warn","title":"Pimoroni 전용 센서 2종 주의",
        "html":"VL53L1X·ICM20948의 Pimoroni '브레이크아웃 가든' 정품은 국내 재고가 들쭉날쭉합니다. 엘레파츠 Pimoroni관 주문 또는 <b>일반 호환모듈</b>로 대체하면 점퍼선 배선만 추가됩니다. (P6는 어차피 책이 직접 만든 클래스를 쓰므로 일반 모듈도 OK.) 두 센서는 P6·P7에만 쓰여 입문~AI(P1~5, P8~9)에는 영향이 없습니다."},
     ]},
     {"title":"예산 — 15팀(30명) 기준","items":[
       {"type":"concept","items":[
         {"t":"입문 세트 (P1~4)","d":"피코+Explorer Base+BME688 ≈ <b>6만~7만원/팀</b>"},
         {"t":"핵심 세트 (P1~5·P8·9)","d":"+HuskyLens+서보+부저 ≈ <b>13만원/팀</b>"},
         {"t":"풀세트 (P1~9)","d":"+포텐셔미터+VL53L1X+IMU ≈ <b>15만~18만원/팀</b>"},
         {"t":"15팀 핵심 세트 총액","d":"약 <b>195만원</b> (HuskyLens 15대 보유 시 약 78만원 절감)"},
       ]},
       {"type":"callout","kind":"tip","title":"알뜰 운영 팁",
        "html":"① HuskyLens는 P8 진입 시점에만 배포 ② VL53L1X·IMU는 시연용 2~3대만 ③ 단체 구매 시 디바이스마트/아이씨뱅큐 견적 문의 ④ 급하지 않으면 AliExpress 직구로 Explorer Base·센서 30~40% 절감(배송 2~3주)."},
       {"type":"linkbtn","label":"원전: Arm University · RPi-Pico-projects-for-schools (무료)","href":"https://github.com/arm-university/RPi-Pico-projects-for-schools"},
       {"type":"linkbtn","label":"Arm Education · 교재 소개 페이지","href":"https://www.arm.com/resources/education/schools/content/raspberry-pi-pico-for-schools"},
     ]},
   ]},
]

# ===================================================================
#  추가 CSS
# ===================================================================
EXTRA_CSS = '''
.proc-wrap{max-width:760px;overflow-x:auto;margin:14px 0;}
.proc{width:100%;border-collapse:collapse;font-size:13.5px;}
.proc th,.proc td{border-bottom:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;}
.proc th{background:var(--code-bg);font-weight:700;font-size:12.5px;color:#55524c;}
.opt{font-size:11px;color:#a08;background:#fbeef6;border-radius:5px;padding:0 6px;margin-left:3px;}
.gg-row{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0 4px;max-width:720px;}
.gg{font-size:11.5px;font-weight:700;color:#0d7a5f;background:#e7f7f0;border:1px solid #bfe9d9;
  border-radius:999px;padding:3px 11px;}
.hw-svg{width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px;font-family:var(--font);}
.figure{margin:14px 0;max-width:760px;}
.stretch{background:#f5fbff;border:1px solid #d4e9f7;border-left:4px solid #06B6D4;border-radius:10px;
  padding:14px 18px;margin:14px 0;max-width:720px;}
.stretch-t{font-weight:800;font-size:13.5px;margin-bottom:6px;color:#0b7285;}
.stretch ul{margin:0;padding-left:20px;}.stretch li{font-size:13.5px;margin:4px 0;}
.final{background:#f3fbf6;border:1px solid #cdebd8;border-left:4px solid #22a06b;border-radius:10px;
  padding:14px 18px;margin:14px 0;max-width:720px;}
.final-t{font-weight:800;font-size:13.5px;margin-bottom:5px;color:#198754;}
.final p{margin:0;font-size:13.5px;line-height:1.7;}
.prompt-block{border-color:color-mix(in srgb,var(--accent) 30%,var(--line));}
.prompt-block .block-head{background:color-mix(in srgb,var(--accent) 8%,#fff);
  border-bottom-color:color-mix(in srgb,var(--accent) 18%,var(--line));}
.prompt-block .block-label{color:color-mix(in srgb,var(--accent) 55%,#37352f);}
.prompt-ico{font-size:15px;}
.prompt-body{font-family:var(--mono);font-size:12.5px;line-height:1.7;color:#3a3833;
  white-space:pre-wrap;word-break:break-word;padding:15px 18px;
  background:color-mix(in srgb,var(--accent) 4%,#fff);}
'''

TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<title>피코 2 WH로 만드는 AI·IoT 9 프로젝트 — Arm 교재 한국어판</title>
<meta name="description" content="Arm Education의 Raspberry Pi Pico W projects for schools(76쪽)를 Pico 2 WH + Pimoroni Explorer Base 기준으로 한국어화한 교재 — 버튼·환경센서·데이터분석·IoT·상태기계·9축IMU·ToF·AI 얼굴인식·캡스톤까지, UN Global Goals 연계와 복사해 바로 쓰는 MicroPython 코드.">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.9.0/build/styles/atom-one-dark.min.css">
<style>
:root{
  --bg:#ffffff; --fg:#37352f; --muted:#7b7872; --line:#ededec;
  --sidebar:#fbfbfa; --code-bg:#f7f6f3; --radius:10px;
  --font:'Pretendard',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  --mono:'SFMono-Regular',ui-monospace,Menlo,Consolas,'D2Coding',monospace;
}
*{box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{margin:0;font-family:var(--font);color:var(--fg);background:var(--bg);line-height:1.65;-webkit-font-smoothing:antialiased;}
a{color:inherit;text-decoration:none;}
.ilink{color:#3b47c2;text-decoration:underline;text-underline-offset:2px;font-weight:600;}
.ilink:hover{color:#5b6cf0;}
.layout{display:flex;max-width:1180px;margin:0 auto;}
.sidebar{position:sticky;top:0;height:100vh;width:280px;flex:0 0 280px;overflow-y:auto;
  background:var(--sidebar);border-right:1px solid var(--line);padding:26px 16px 60px;}
.brand{font-weight:800;font-size:15px;padding:6px 10px 14px;letter-spacing:-.02em;}
.brand small{display:block;font-weight:500;color:var(--muted);font-size:12px;margin-top:3px;}
.nav-ch{margin-top:10px;}
.nav-ch-link{display:flex;align-items:center;gap:8px;font-weight:700;font-size:13.5px;padding:7px 10px;border-radius:7px;}
.nav-ch-link:hover{background:#efefee;}
.nav-dot{width:9px;height:9px;border-radius:50%;flex:0 0 9px;}
.nav-secs{display:flex;flex-direction:column;margin:2px 0 8px 18px;border-left:1px solid var(--line);}
.nav-sec{font-size:12.5px;color:var(--muted);padding:5px 10px;border-left:2px solid transparent;margin-left:-1px;}
.nav-sec:hover{color:var(--fg);}
.nav-sec.active{color:var(--fg);font-weight:600;border-left-color:var(--fg);}
.main{flex:1;min-width:0;padding:0 56px 120px;}
.hero{padding:64px 0 30px;border-bottom:1px solid var(--line);margin-bottom:18px;}
.hero h1{font-size:38px;font-weight:800;letter-spacing:-.03em;margin:0 0 14px;line-height:1.2;}
.hero p{font-size:15.5px;color:var(--muted);margin:0 0 22px;max-width:670px;}
.stats{display:flex;gap:10px;flex-wrap:wrap;}
.stat{display:flex;align-items:baseline;gap:7px;background:var(--code-bg);border:1px solid var(--line);
  border-radius:999px;padding:7px 15px;font-size:13px;color:var(--muted);}
.stat b{font-size:15px;color:var(--fg);font-weight:800;}
.chapter{padding-top:30px;}
.ch-head{margin:40px 0 8px;}
.ch-num{font-size:12px;font-weight:800;letter-spacing:.12em;}
.ch-title{display:flex;align-items:center;gap:12px;font-size:27px;font-weight:800;letter-spacing:-.02em;margin:6px 0 8px;}
.ch-bar{width:5px;height:26px;border-radius:3px;flex:0 0 5px;}
.ch-sub{color:var(--muted);font-size:14.5px;margin:0 0 6px;max-width:680px;}
.sec{padding-top:14px;}
.sec-title{font-size:16.5px;font-weight:700;margin:30px 0 12px;letter-spacing:-.01em;padding-bottom:7px;border-bottom:1px solid var(--line);}
.prose{font-size:14.5px;margin:12px 0;max-width:720px;}
.prose code,.callout-body code,.concept-d code,.steps code,.m-row code,.qa-a code,.dig-body code,.proc code{
  font-family:var(--mono);font-size:12.5px;background:var(--code-bg);border:1px solid var(--line);
  border-radius:4px;padding:1px 6px;}
.goals{background:#f8f9ff;border:1px solid #e6e8fb;border-radius:12px;padding:16px 20px;margin:14px 0;max-width:720px;}
.goals-t{font-weight:800;font-size:14px;margin-bottom:8px;}
.goals ul{margin:0;padding-left:20px;}
.goals li{font-size:13.5px;margin:4px 0;}
.why{background:#fffdf5;border:1px solid #f1e9cf;border-radius:12px;padding:16px 20px;margin:14px 0;max-width:720px;}
.why-t{font-weight:800;font-size:14px;margin-bottom:6px;}
.why p{margin:0;font-size:14px;}
.callout{border-radius:10px;padding:14px 18px;margin:14px 0;max-width:720px;border:1px solid var(--line);border-left-width:4px;}
.callout-head{font-weight:800;font-size:13.5px;margin-bottom:6px;}
.callout-body{font-size:13.5px;}
.callout.tip{background:#f0faf4;border-left-color:#22c55e;}
.callout.warn{background:#fff6f0;border-left-color:#f97316;}
.callout.info{background:#f0f7ff;border-left-color:#3b82f6;}
.callout.key{background:#f7f0ff;border-left-color:#8b5cf6;}
.linkbtn{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #d6d5d2;
  border-radius:9px;padding:9px 16px;font-size:13.5px;font-weight:600;margin:8px 8px 8px 0;transition:.15s;}
.linkbtn:hover{border-color:#9b9b97;background:var(--code-bg);}
.check-list{list-style:none;padding:0;margin:12px 0;max-width:720px;}
.check-list li{font-size:14px;padding:7px 0 7px 30px;position:relative;border-bottom:1px solid var(--line);}
.check-list li:before{content:"\2705";position:absolute;left:4px;top:7px;font-size:14px;}
.concept-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:14px 0;max-width:760px;}
.concept{background:var(--code-bg);border:1px solid var(--line);border-radius:10px;padding:13px 15px;}
.concept-t{font-weight:800;font-size:13.5px;margin-bottom:5px;}
.concept-d{font-size:13px;color:#55524c;}
.concept-d code{word-break:break-all;}
.steps{margin:12px 0;padding-left:0;counter-reset:s;list-style:none;max-width:720px;}
.steps li{position:relative;padding:10px 0 10px 40px;border-bottom:1px solid var(--line);font-size:14px;}
.steps li:before{counter-increment:s;content:counter(s);position:absolute;left:0;top:9px;width:26px;height:26px;
  background:#37352f;color:#fff;border-radius:50%;text-align:center;line-height:26px;font-size:13px;font-weight:700;}
.steps li>b{display:block;margin-bottom:2px;}
.mistakes{margin:12px 0;max-width:720px;}
.mistake{border:1px solid #f0d9d9;border-radius:10px;padding:12px 15px;margin:10px 0;background:#fffafa;}
.m-sym{font-weight:700;font-size:13.5px;color:#c0392b;margin-bottom:7px;}
.m-row{font-size:13px;margin:4px 0;padding-left:2px;}
.m-tag{display:inline-block;font-size:11px;font-weight:700;color:#fff;background:#bbb;border-radius:5px;
  padding:1px 7px;margin-right:7px;}
.m-tag.fix{background:#22a06b;}
.checks{margin:12px 0;max-width:720px;}
.qa{border:1px solid var(--line);border-radius:9px;margin:8px 0;background:#fff;}
.qa summary{cursor:pointer;padding:11px 15px;font-size:13.8px;font-weight:600;list-style:none;}
.qa summary:before{content:"\2753 ";}
.qa[open] summary{border-bottom:1px solid var(--line);}
.qa-a{padding:11px 15px;font-size:13.5px;color:#55524c;}
.qa-a:before{content:"\2705 ";}
.dig{border:1px solid #dde2f2;border-left:4px solid #6b7cff;border-radius:10px;margin:14px 0;max-width:760px;
  background:linear-gradient(180deg,#fafbff,#fff);}
.dig summary{cursor:pointer;padding:12px 16px;font-weight:700;font-size:13.5px;color:#3a45a8;list-style:none;}
.dig summary::-webkit-details-marker{display:none;}
.dig summary:after{content:"\25be";float:right;color:#9aa1cf;transition:.2s;}
.dig[open] summary:after{transform:rotate(180deg);}
.dig[open] summary{border-bottom:1px solid #e7eaf7;}
.dig-body{padding:14px 16px;font-size:13.5px;line-height:1.8;color:#44464f;}
.dig-body b{color:#2f3a96;}
.codefold{margin:12px 0;max-width:840px;}
.codefold>summary{cursor:pointer;list-style:none;padding:11px 15px;border:1px dashed #cfd3e6;border-radius:10px;
  background:#f7f8fd;font-size:13px;font-weight:700;color:#4a4f74;}
.codefold>summary::-webkit-details-marker{display:none;}
.codefold>summary:before{content:"\1F4C4 ";}
.codefold>summary:after{content:"  \25be";color:#aab;}
.codefold[open]>summary:after{content:"  \25b4";}
.codefold[open]>summary{border-style:solid;border-color:var(--line);border-bottom:none;
  border-radius:10px 10px 0 0;background:var(--code-bg);}
.codefold .fold-hint{font-weight:500;color:#9aa;}
.codefold .block{margin:0;border-radius:0 0 10px 10px;}
.pico-accent{background:linear-gradient(120deg,#5B6CF0,#E0568A);-webkit-background-clip:text;
  background-clip:text;color:transparent;font-weight:900;}
.brand-emoji{font-size:17px;}
.pk{background:linear-gradient(120deg,#5B6CF0,#E0568A);color:#fff;font-weight:900;
  border-radius:7px;padding:0 .26em;margin:0 .02em;}
.block{border:1px solid var(--line);border-radius:var(--radius);margin:12px 0;overflow:hidden;background:#fff;max-width:840px;}
.block-head{display:flex;align-items:center;gap:9px;padding:9px 13px;background:var(--code-bg);border-bottom:1px solid var(--line);}
.block-label{font-size:12.5px;font-weight:600;color:#55524c;flex:1;min-width:0;}
.lang-tag{font-family:var(--mono);font-size:10.5px;font-weight:700;color:var(--muted);
  background:#fff;border:1px solid var(--line);border-radius:5px;padding:1px 7px;letter-spacing:.04em;}
.copy-btn{font-family:var(--font);font-size:11.5px;font-weight:600;color:var(--muted);cursor:pointer;
  background:#fff;border:1px solid var(--line);border-radius:6px;padding:4px 11px;transition:.15s;flex:0 0 auto;}
.copy-btn:hover{color:var(--fg);border-color:#d6d5d2;}
.copy-btn.done{color:#0a7f54;border-color:#9bd9bd;background:#f0faf5;}
.code-block pre{margin:0;padding:16px 18px;overflow-x:auto;background:#282c34;}
.code-block code{font-family:var(--mono);font-size:13px;line-height:1.62;background:none;padding:0;color:#abb2bf;}
.code-block .block-head{background:#21252b;border-bottom-color:#181b20;}
.code-block .block-label{color:#c7cdd6;}
.code-block .lang-tag{color:#9aa3b2;background:#2c313a;border-color:#3a4150;}
.code-block .copy-btn{color:#aeb6c2;background:#2c313a;border-color:#3a4150;}
.code-block .copy-btn:hover{color:#fff;border-color:#5a6275;}
.code-block .copy-btn.done{color:#79e3b4;border-color:#2f6b4f;background:#1f3a2c;}
.fw-card{border:1px solid color-mix(in srgb,#5B6CF0 30%,var(--line));border-radius:14px;
  background:linear-gradient(180deg,color-mix(in srgb,#5B6CF0 7%,#fff),#ffffff);padding:22px 24px;margin:12px 0 18px;max-width:840px;}
.fw-top{display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;}
.fw-badge{display:inline-block;font-size:11.5px;font-weight:700;color:#3B47C2;
  background:color-mix(in srgb,#5B6CF0 13%,#fff);border-radius:999px;padding:3px 12px;margin-bottom:9px;}
.fw-title{margin:0 0 5px;font-size:19px;font-weight:800;letter-spacing:-.01em;}
.fw-meta{margin:0;color:var(--muted);font-size:13px;}.fw-meta b{color:var(--fg);}
.dl-btn{display:inline-flex;align-items:center;background:#5B6CF0;color:#fff;font-weight:700;
  font-size:14.5px;border-radius:11px;padding:13px 22px;white-space:nowrap;
  box-shadow:0 5px 16px color-mix(in srgb,#5B6CF0 38%,transparent);transition:.15s;}
.dl-btn:hover{background:#4a5ae0;transform:translateY(-1px);}
.fw-steps-wrap{margin-top:18px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 18px 16px;}
.fw-steps-title{font-size:12.5px;font-weight:700;color:#3B47C2;margin-bottom:6px;}
.fw-steps{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:7px;font-size:13.5px;color:var(--fg);line-height:1.5;}
.fw-dim{color:var(--muted);}
.fw-steps code,.fw-note code{font-family:var(--mono);font-size:12px;background:var(--code-bg);
  border:1px solid var(--line);border-radius:4px;padding:1px 6px;}
.fw-note{margin:14px 0 0;font-size:12.5px;color:var(--muted);line-height:1.55;}
.fw-note a{color:#3B47C2;text-decoration:underline;}
footer{margin-top:60px;padding-top:24px;border-top:1px solid var(--line);color:var(--muted);font-size:12.5px;}
.menu-btn{display:none;position:fixed;top:14px;left:14px;z-index:50;background:#fff;border:1px solid var(--line);
  border-radius:9px;width:42px;height:42px;font-size:18px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.07);}
.scrim{display:none;}
/*EXTRA_CSS*/
@media(max-width:920px){
  .main{padding:0 22px 100px;}
  .hero{padding-top:74px;}
  .hero h1{font-size:30px;}
  .menu-btn{display:block;}
  .sidebar{position:fixed;left:0;top:0;z-index:45;transform:translateX(-100%);transition:.25s;box-shadow:0 0 40px rgba(0,0,0,.12);}
  .sidebar.open{transform:none;}
  .scrim.show{display:block;position:fixed;inset:0;background:rgba(0,0,0,.3);z-index:44;}
}
</style>
</head>
<body>
<button class="menu-btn" id="menuBtn" aria-label="메뉴">☰</button>
<div class="scrim" id="scrim"></div>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="brand"><span class="brand-emoji">🐣🤖</span> 피코 <span class="pk">AI</span>·<span class="pk">IoT</span> 9 프로젝트<small>Arm Education 교재 한국어판 · <span class="pico-accent">Pico 2 WH</span></small></div>
    /*NAV*/
  </aside>
  <main class="main">
    <header class="hero">
      <h1>피코 2 WH로 만드는<br><span class="pk">AI</span>·<span class="pk">IoT</span> 9 프로젝트 🤖</h1>
      <p>Arm Education의 <b>Raspberry Pi Pico W projects for schools</b>(76쪽 교재) 본문·코드·<b>UN Global Goals</b> 연계를 직접 읽고, <b><span class="pico-accent">Pico 2 WH</span> + Pimoroni Explorer Base</b> 기준으로 한국어화했어요. 주변 문제를 데이터로 <b>탐구</b>하고, 직접 타이핑해 이해한 뒤 <b>AI 프롬프트로 확장하는 바이브 코딩</b>까지 — 환경센서·데이터분석·IoT·상태기계·온디바이스 AI를 모두 <b>복사해 바로 실행</b>할 수 있습니다. 🌈</p>
      <div class="stats">
        <div class="stat"><b>/*NCH*/</b>개 프로젝트</div>
        <div class="stat"><b>/*NCODE*/</b>개 코드 블록</div>
        <div class="stat"><b>/*NPROMPT*/</b>개 AI 프롬프트</div>
      </div>
    </header>
    /*MAIN*/
    <footer>
      Raspberry Pi Pico 2 WH · Pimoroni Explorer Base · MicroPython · Thonny<br>
      원전: <a class="ilink" href="https://github.com/arm-university/RPi-Pico-projects-for-schools" target="_blank" rel="noopener">Arm University — RPi-Pico-projects-for-schools</a> (ISBN 978-1-911531-46-3, 비상업·교육용 자유 이용) · 한국어 각색본은 연수·수업에 자유롭게 활용하세요.
    </footer>
  </main>
</div>
<script src="https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.9.0/build/highlight.min.js"></script>
<script>
try{ if(window.hljs){ document.querySelectorAll('pre code').forEach(el=>{ try{hljs.highlightElement(el);}catch(e){} }); } }catch(e){}
function fallbackCopy(text){
  const ta=document.createElement('textarea');
  ta.value=text; ta.setAttribute('readonly','');
  ta.style.position='fixed'; ta.style.top='-9999px';
  document.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, text.length);
  let ok=false; try{ ok=document.execCommand('copy'); }catch(e){}
  document.body.removeChild(ta); return ok;
}
function flash(btn, msg, good){
  btn.textContent=msg; if(good) btn.classList.add('done');
  setTimeout(()=>{ btn.textContent='복사'; btn.classList.remove('done'); }, 1400);
}
document.querySelectorAll('.block').forEach(block=>{
  const btn=block.querySelector('.copy-btn'); if(!btn) return;
  btn.addEventListener('click', async ()=>{
    const code=block.querySelector('code');
    const body=block.querySelector('.prompt-body');
    const text=code?code.textContent:(body?body.textContent:'');
    try{
      if(navigator.clipboard && window.isSecureContext){
        await navigator.clipboard.writeText(text); flash(btn,'복사됨',true);
      }else{ const ok=fallbackCopy(text); flash(btn, ok?'복사됨':'복사 실패', ok); }
    }catch(e){ const ok=fallbackCopy(text); flash(btn, ok?'복사됨':'복사 실패', ok); }
  });
});
const sb=document.getElementById('sidebar'),scrim=document.getElementById('scrim'),mb=document.getElementById('menuBtn');
function toggle(o){sb.classList.toggle('open',o);scrim.classList.toggle('show',o);}
mb.addEventListener('click',()=>toggle(!sb.classList.contains('open')));
scrim.addEventListener('click',()=>toggle(false));
sb.addEventListener('click',e=>{if(e.target.closest('a')&&window.innerWidth<=920)toggle(false);});
const secs=[...document.querySelectorAll('.sec, .chapter')];
const links=new Map();
document.querySelectorAll('.nav-sec,.nav-ch-link').forEach(a=>links.set(a.dataset.target,a));
const io=new IntersectionObserver(es=>{
  es.forEach(e=>{if(e.isIntersecting){
    document.querySelectorAll('.nav-sec.active').forEach(x=>x.classList.remove('active'));
    const l=links.get(e.target.id); if(l&&l.classList.contains('nav-sec'))l.classList.add('active');
  }});
},{rootMargin:'-10% 0px -80% 0px',threshold:0});
secs.forEach(s=>io.observe(s));
</script>
</body>
</html>'''

TEMPLATE = TEMPLATE.replace("/*EXTRA_CSS*/", EXTRA_CSS)

with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(render())
print(f"생성 완료 · 프로젝트 {len([c for c in CHAPTERS if c['id'].startswith('p')])}개 · 코드 {n_code} · 프롬프트 {n_prompt}")
