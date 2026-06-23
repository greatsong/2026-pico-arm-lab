# -*- coding: utf-8 -*-
"""피코 2 WH로 만드는 AI·IoT 9 프로젝트 — 한국어 교재 사이트 생성기

원전: Arm Education 「Raspberry Pi Pico Projects for Schools」(16~18세, 9개 프로젝트)
  https://github.com/arm-university/RPi-Pico-projects-for-schools  (자유 라이선스)
각색: Raspberry Pi Pico 2 WH + Pimoroni Pico Explorer Base 기준으로 한국어화.
스타일: 2026-vibe-pico 프로젝트의 '바이브 피지컬 코딩' 디자인 시스템을 그대로 계승.

- 모든 코드는 snippets/ 의 .py 파일에서 읽어 '복사하면 그대로 도는' 형태로 싣는다.
- 독학 교재 흐름: 왜 배우나요 → 핵심개념 → 따라하기 → 전체코드 → 실수 → 점검.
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

# ===================================================================
#  펌웨어 카드 (Pimoroni MicroPython · 이 교재는 Pimoroni 라이브러리 필수)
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
  <p class="fw-note">⚠️ 일반 MicroPython <code>.uf2</code>를 설치하면 <code>import picographics</code>, <code>import breakout_bme68x</code> 등이 동작하지 않습니다. 반드시 <b>Pimoroni RP2350(Pico 2 W) 빌드</b>를 사용하세요. · 일부 센서(HuskyLens·VL53L1X·ICM20948)는 별도 라이브러리 <code>.py</code>를 피코에 함께 올려야 합니다.</p>
</div>'''

HW_LIST = '''<div class="goals" style="background:#f7fbff;border-color:#d9e8fb">
  <div class="goals-t">🧰 팀별 준비물 (2인 1팀 기준)</div>
  <ul>
    <li><b>Raspberry Pi Pico 2 WH</b> — 헤더 납땜된 버전(WH)이라 바로 꽂기만 하면 됩니다.</li>
    <li><b>Pimoroni Pico Explorer Base</b> — LCD·버튼·스피커·브레드보드 일체형 베이스보드(이 교재의 기본 무대).</li>
    <li><b>BME688</b> 환경센서 (프로젝트 2·3·6)</li>
    <li><b>HuskyLens</b> AI 카메라 (프로젝트 8·9) — <b>팀당 1대</b></li>
    <li><b>서보모터·점퍼선</b> (프로젝트 9)</li>
    <li><i>선택</i>: VL53L1X 거리센서(P7), ICM20948 9축 IMU(P6)</li>
  </ul>
  <p style="margin:8px 0 0;font-size:13px;color:#7b7872">정확한 구매처·가격·예산은 맨 아래 <b>부록 A</b>에 정리했어요.</p>
</div>'''

# ===================================================================
#  아이템 렌더러 (2026-vibe-pico와 동일 규격)
# ===================================================================
def render_item(it, accent):
    global n_code, n_prompt
    t = it["type"]
    if t == "text":
        return f'<p class="prose">{it["html"]}</p>'
    if t == "raw":
        return it["html"]
    if t == "step_head":
        return f'<p class="step-head">{it["html"]}</p>'
    if t == "linkbtn":
        return (f'<a class="linkbtn" href="{esc(it["href"])}" target="_blank" rel="noopener">'
                f'🔗 {esc(it["label"])}</a>')
    if t == "callout":
        icons = {"tip": "💡", "warn": "⚠️", "info": "ℹ️", "key": "🔑"}
        ic = icons.get(it["kind"], "💡")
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
        rows = ""
        for c in it["items"]:
            rows += (f'<details class="qa"><summary>{c["q"]}</summary>'
                     f'<div class="qa-a">{c["a"]}</div></details>')
        return f'<div class="checks">{rows}</div>'
    if t == "dig":
        return (f'<details class="dig"><summary>🔬 더 알아보기 — {esc(it["title"])}</summary>'
                f'<div class="dig-body">{it["html"]}</div></details>')
    if t == "code":
        n_code += 1
        raw = it["code"] if "code" in it else load(it["file"])
        raw = raw.rstrip("\n")
        code = esc(raw)
        tag = it["lang"].upper()
        label = esc(it["label"]) if it.get("label") else "코드"
        block = (f'<div class="block code-block">'
                 f'<div class="block-head"><span class="block-label">{label}</span>'
                 f'<span class="lang-tag">{tag}</span>'
                 f'<button class="copy-btn" aria-label="복사">복사</button></div>'
                 f'<pre><code class="language-{it["lang"]}">{code}</code></pre></div>')
        if it.get("fold"):
            lines = raw.count("\n") + 1
            return (f'<details class="codefold"><summary>{label} '
                    f'<span class="fold-hint">· {lines}줄 · 펼쳐서 복사</span></summary>'
                    f'{block}</details>')
        return block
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

        goals = "".join(f'<li>{g}</li>' for g in c.get("goals", []))
        intro = ''
        if goals:
            intro += f'<div class="goals"><div class="goals-t">🎯 이 프로젝트를 마치면</div><ul>{goals}</ul></div>'
        if c.get("why"):
            intro += f'<div class="why"><div class="why-t">💡 왜 배우나요?</div><p>{c["why"]}</p></div>'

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
    out = out.replace("/*NCH*/", str(len([c for c in CHAPTERS if c["id"].startswith("p")])))
    return out

# ===================================================================
#  콘텐츠 정의 — 9개 프로젝트 + 시작하기 + 부록 A
# ===================================================================
def code(file, label, fold=False):
    return {"type": "code", "lang": "python", "file": file, "label": label, "fold": fold}

CHAPTERS = [
  # ---------- 시작하기 ----------
  {"id":"start","num":"START","title":"시작하기 — 보드·펌웨어·도구","accent":"#5B6CF0",
   "subtitle":"Pico 2 WH + Pimoroni Explorer Base를 켜고, Thonny로 첫 코드를 올리기까지.",
   "goals":["피코 2 W에 Pimoroni 펌웨어를 설치할 수 있다.","Explorer Base의 버튼·LCD·핀 배치를 안다.","Thonny로 코드를 업로드해 실행할 수 있다."],
   "why":"이 교재의 모든 센서·화면 코드는 Pimoroni 라이브러리에 기댑니다. 첫 단추(펌웨어)를 정확히 끼우면 이후 9개 프로젝트가 막힘없이 흘러갑니다.",
   "extra": FW_CARD + HW_LIST,
   "sections":[
     {"title":"Explorer Base 한눈에","items":[
       {"type":"concept","items":[
         {"t":"버튼 A·B·X·Y","d":"각각 <code>GP12·GP13·GP14·GP15</code>. 풀업이라 누르면 0."},
         {"t":"LCD 240×240","d":"<code>DISPLAY_PICO_EXPLORER</code>로 접근. 영문·숫자 글꼴."},
         {"t":"I2C 센서","d":"<code>SDA=GP20, SCL=GP21</code>. BME688·IMU·ToF 모두 여기로."},
         {"t":"내장 스피커·모터","d":"부저(P9)와 모터 드라이버 내장."},
       ]},
       {"type":"callout","kind":"info","title":"피코 2 WH로 충분합니다",
        "html":"Pico 2 WH는 Pico W와 핀 배치가 같아 Explorer Base에 그대로 꽂힙니다. RAM·속도는 오히려 2배 이상이라 데이터·AI 프로젝트에 여유롭습니다."},
     ]},
   ]},

  # ---------- 프로젝트 1 ----------
  {"id":"p1","num":"PROJECT 1","title":"입력 → 상태 → 출력","accent":"#E0568A",
   "subtitle":"버튼을 누르면 LED가 20초 켜졌다 스스로 꺼진다 — '상태 변수'로 시간을 센다.",
   "goals":["디지털 입력(버튼)과 출력(LED)을 다룬다.","풀업(PULL_UP)이 왜 필요한지 설명할 수 있다.","변수로 시간을 세는 '상태' 개념을 익힌다."],
   "why":"단순 깜빡임이 아니라 '입력이 상태를 바꾸고, 상태가 출력을 만든다'는 모든 프로그램의 기본 골격을 첫 프로젝트에서 몸에 익힙니다.",
   "sections":[
     {"title":"핵심 개념","items":[
       {"type":"concept","items":[
         {"t":"PULL_UP(풀업)","d":"버튼을 안 누르면 1, 누르면 0. 전기적으로 '떠 있는' 입력을 안정시키는 장치."},
         {"t":"상태 변수","d":"<code>countdown</code> 하나로 'LED를 몇 초 더 켤지'를 기억한다."},
         {"t":"무한 루프","d":"<code>while True:</code> 안에서 매 순간 입력을 확인하고 출력을 갱신."},
       ]},
       {"type":"callout","kind":"key","title":"버튼은 '재충전' 스위치",
        "html":"누를 때마다 <code>countdown</code>을 20으로 되돌립니다. 그래서 켜져 있는 동안 다시 누르면 시간이 연장돼요."},
     ]},
     {"title":"전체 코드","items":[
       code("snippets/p1_button_led.py","프로젝트 1 — 버튼으로 LED 20초 켜기"),
     ]},
     {"title":"실수 & 점검","items":[
       {"type":"mistakes","items":[
         {"sym":"버튼을 눌러도 반응이 없어요","cause":"버튼 핀 번호가 틀렸거나 풀업을 안 줬다.","fix":"Explorer Base의 A버튼은 <code>GP12</code>, <code>Pin.PULL_UP</code>으로 설정했는지 확인."},
         {"sym":"LED가 안 켜져요","cause":"<code>Pin(\"LED\")</code> 대신 숫자 핀을 썼다.","fix":"피코 2 W 내장 LED는 문자열 <code>\"LED\"</code>로 지정합니다."},
       ]},
       {"type":"check","items":[
         {"q":"왜 버튼을 안 눌렀는데 value()가 1인가요?","a":"풀업 저항이 핀을 평소 1(HIGH)로 끌어올려 두기 때문입니다. 누르면 GND와 연결돼 0이 됩니다."},
         {"q":"20초를 30초로 바꾸려면?","a":"<code>TIME_FOR_LIGHT = 30</code> 한 줄만 고치면 됩니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 2 ----------
  {"id":"p2","num":"PROJECT 2","title":"환경 데이터 표시","accent":"#F59E0B",
   "subtitle":"BME688로 온·습·기압을 읽어 LCD에 띄운다 — I2C와 화면 그리기 입문.",
   "goals":["I2C로 센서와 통신한다.","센서가 돌려주는 여러 값을 변수로 받는다.","PicoGraphics로 화면에 글자를 그린다."],
   "why":"눈에 보이지 않는 공기의 상태를 숫자로 '측정'하고 화면에 '표시'하는 순간, 피지컬 컴퓨팅의 핵심(센서→데이터→표현)이 손에 잡힙니다.",
   "sections":[
     {"title":"핵심 개념","items":[
       {"type":"concept","items":[
         {"t":"I2C 주소","d":"센서마다 고유 번호. BME688은 보통 <code>0x76</code>."},
         {"t":"튜플 언패킹","d":"<code>t, h, p, *_ = bme.read()</code> — 7개 중 앞 4개만 받기."},
         {"t":"Pen(펜)","d":"PicoGraphics는 색을 '펜'으로 만들어 글자·도형을 그린다."},
       ]},
       {"type":"callout","kind":"warn","title":"LCD에는 한글이 안 나와요",
        "html":"내장 비트맵 글꼴은 영문·숫자만 지원합니다. 그래서 화면 라벨은 <code>Temp</code>처럼 영어로 쓰고, 한글은 셸 출력·주석에만 씁니다."},
     ]},
     {"title":"전체 코드","items":[
       {"type":"callout","kind":"info","title":"먼저 센서를 꽂으세요","html":"BME688을 Explorer Base의 I2C(브레이크아웃) 자리에 연결합니다. SDA=GP20, SCL=GP21."},
       code("snippets/p2_sensor_display.py","프로젝트 2 — 환경값을 LCD에 표시"),
     ]},
     {"title":"실수 & 점검","items":[
       {"type":"mistakes","items":[
         {"sym":"<code>OSError</code> / 센서를 못 찾아요","cause":"I2C 주소가 다르거나 배선이 헐겁다.","fix":"주소를 <code>0x77</code>로도 시도하고, SDA/SCL 핀과 케이블을 다시 확인."},
         {"sym":"화면이 까맣게만 나와요","cause":"<code>display.update()</code>를 빼먹었다.","fix":"그리기 후 반드시 <code>update()</code>를 호출해야 화면에 반영됩니다."},
       ]},
       {"type":"check","items":[
         {"q":"기압을 hPa로 바꾸려면?","a":"BME는 Pa로 주므로 100으로 나눕니다 — 코드의 <code>pressure/100</code>."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 3 ----------
  {"id":"p3","num":"PROJECT 3","title":"환경 데이터 분석","accent":"#22C55E",
   "subtitle":"피코로 CSV를 쌓고, PC의 Pandas·Matplotlib로 그래프를 그린다 — 풀스택 데이터 과학.",
   "goals":["센서값을 파일(CSV)로 저장한다.","피코의 파일을 PC로 내려받는다.","Pandas로 요약 통계를 내고 그래프를 그린다."],
   "why":"마이크로컨트롤러는 '수집', PC는 '분석'. 이 둘을 잇는 순간 학생은 진짜 데이터 과학의 파이프라인 전체를 경험합니다.",
   "sections":[
     {"title":"1) 피코에서 데이터 쌓기","items":[
       code("snippets/p3_logger.py","프로젝트 3-A — 60초간 CSV로 기록"),
       {"type":"callout","kind":"tip","title":"파일 내려받기","html":"Thonny의 파일 패널에서 피코의 <code>environment.csv</code>를 우클릭 → '이 컴퓨터에 저장'으로 PC로 가져옵니다."},
     ]},
     {"title":"2) PC에서 분석하기","items":[
       {"type":"callout","kind":"warn","title":"이 코드는 피코가 아니라 PC에서!","html":"Pandas·Matplotlib는 피코에 없습니다. PC 파이썬에서 <code>pip install pandas matplotlib</code> 후 실행하세요."},
       code("snippets/p3_analyze.py","프로젝트 3-B — Pandas로 요약·그래프"),
     ]},
     {"title":"점검","items":[
       {"type":"check","items":[
         {"q":"평균 온도는 어떻게 보나요?","a":"<code>df.describe()</code> 출력의 temperature 열 'mean' 행, 또는 <code>df['temperature'].mean()</code>."},
         {"q":"측정 시간을 10분으로 늘리려면?","a":"로거의 <code>range(60)</code>을 <code>range(600)</code>으로 바꿉니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 4 ----------
  {"id":"p4","num":"PROJECT 4","title":"IoT의 'I' — 인터넷 연결","accent":"#3B82F6",
   "subtitle":"피코 2 W가 와이파이에 붙고, 공개 API로 인터넷 데이터를 받아온다.",
   "goals":["피코 2 W를 와이파이에 연결한다.","HTTP GET 요청으로 데이터를 받는다.","JSON 응답에서 원하는 값을 꺼낸다."],
   "why":"센서로 모은 우리 데이터에, 인터넷의 방대한 공개 데이터를 더하면 프로젝트의 폭이 폭발적으로 넓어집니다. 그 출발이 '요청과 응답'입니다.",
   "sections":[
     {"title":"핵심 개념","items":[
       {"type":"concept","items":[
         {"t":"STA 모드","d":"피코가 공유기에 '접속하는' 단말이 되는 모드."},
         {"t":"HTTP GET","d":"'이 주소의 데이터를 주세요'라는 가장 기본적인 인터넷 요청."},
         {"t":"JSON","d":"인터넷이 데이터를 주고받는 표준 형식. 파이썬 딕셔너리처럼 다룬다."},
       ]},
     ]},
     {"title":"전체 코드","items":[
       {"type":"callout","kind":"warn","title":"SSID·비밀번호를 본인 것으로","html":"코드 맨 위 <code>SSID</code>, <code>PASSWORD</code>를 교실 와이파이 정보로 바꿔야 연결됩니다. (2.4GHz 권장)"},
       code("snippets/p4_wifi.py","프로젝트 4 — 와이파이 + 시각 API"),
     ]},
     {"title":"실수 & 점검","items":[
       {"type":"mistakes","items":[
         {"sym":"계속 '연결 중...'만 떠요","cause":"비밀번호 오타 또는 5GHz 전용 와이파이.","fix":"비밀번호를 확인하고 2.4GHz SSID에 연결하세요. 피코 W는 2.4GHz만 지원."},
         {"sym":"<code>response</code>에서 멈춰요","cause":"API 주소가 바뀌었거나 인터넷이 불안정.","fix":"브라우저로 같은 주소를 열어보고, <code>response.close()</code>로 꼭 닫으세요."},
       ]},
       {"type":"check","items":[
         {"q":"연결 성공을 어떻게 눈으로 아나요?","a":"성공 시 내장 LED가 켜지도록 했습니다. 셸에는 IP 주소가 찍힙니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 5 ----------
  {"id":"p5","num":"PROJECT 5","title":"유한상태기계(FSM)","accent":"#8B5CF6",
   "subtitle":"대학 CS 개념인 '상태기계'를 빈칸 골격으로 직접 설계한다 — 이 교재의 백미.",
   "goals":["상태(state)와 전이(transition)로 문제를 모델링한다.","골격 코드를 스스로 채워 완성한다.","버튼 중복 입력을 막는 법을 안다."],
   "why":"신호등·자판기·게임 등 세상의 수많은 장치가 '상태기계'입니다. 정답을 받기보다 직접 상태도를 코드로 옮기며 컴퓨팅 사고를 단련합니다.",
   "sections":[
     {"title":"먼저 골격을 채워보기","items":[
       {"type":"callout","kind":"key","title":"정답을 먼저 보지 마세요",
        "html":"아래 골격의 주석을 코드로 채워 '도서관 입장 카운터'를 완성해 보세요. 막히면 그 다음 완성본과 비교합니다. <b>스스로 설계하는 과정</b>이 이 프로젝트의 핵심입니다."},
       code("snippets/p5_fsm_skeleton.py","프로젝트 5-A — FSM 골격(빈칸 채우기)"),
     ]},
     {"title":"완성본 & 상태도","items":[
       {"type":"dig","title":"상태도(state diagram)",
        "html":"<b>START</b> →(초기화)→ <b>WAITING</b> →(Y버튼 눌림)→ <b>COUNTING</b> →(손 뗌)→ <b>WAITING</b> … 세 상태가 화살표(전이)로 이어집니다. 각 화살표의 '조건'이 곧 <code>if</code> 문이 됩니다."},
       code("snippets/p5_fsm_full.py","프로젝트 5-B — FSM 완성본","fold"),
     ]},
     {"title":"실수 & 점검","items":[
       {"type":"mistakes","items":[
         {"sym":"한 번 눌렀는데 숫자가 막 올라가요","cause":"버튼을 누르고 있는 동안 COUNTING이 반복됐다.","fix":"세고 난 뒤 <code>while button_y.value()==0</code>로 손 뗄 때까지 기다립니다(디바운스)."},
       ]},
       {"type":"check","items":[
         {"q":"상태를 하나 더(예: 종료) 추가하려면?","a":"상수 <code>FINISH = 3</code>을 만들고, 어떤 조건에서 그 상태로 전이할지 <code>elif state == FINISH:</code> 블록을 추가합니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 6 ----------
  {"id":"p6","num":"PROJECT 6","title":"움직임 감지 — 9축 IMU","accent":"#14B8A6",
   "subtitle":"ICM20948로 가속도·자이로를 읽어 보드의 기울기와 움직임을 안다.",
   "goals":["9축 IMU가 무엇을 재는지 안다.","가속도 값으로 기울기를 판별한다.","여러 센서값을 묶어 의미를 만든다(센서 융합 입문)."],
   "why":"스마트폰의 화면 회전, 게임 컨트롤러, 드론의 자세 제어가 모두 IMU에서 출발합니다. '움직임'을 숫자로 읽는 첫 경험입니다.",
   "sections":[
     {"title":"핵심 개념","items":[
       {"type":"concept","items":[
         {"t":"가속도계","d":"중력 방향을 포함한 가속을 잰다 → 기울기 판별에 사용."},
         {"t":"자이로","d":"얼마나 빨리 '회전'하는지 각속도를 잰다."},
         {"t":"지자기","d":"나침반처럼 방향(북쪽)을 잡는다. 합치면 9축."},
       ]},
       {"type":"callout","kind":"info","title":"라이브러리 올리기","html":"<code>breakout_icm20948</code>이 펌웨어에 없으면, Pimoroni 저장소의 라이브러리 <code>.py</code>를 피코에 함께 업로드하세요. 반환 형식(딕셔너리/튜플)은 올린 라이브러리에 맞춰 확인합니다."},
     ]},
     {"title":"전체 코드","items":[
       code("snippets/p6_imu.py","프로젝트 6 — IMU로 기울기 읽기"),
     ]},
     {"title":"점검","items":[
       {"type":"check","items":[
         {"q":"'기울임' 기준값 0.3은 무엇인가요?","a":"가속도 x축 값의 임계값입니다. 더 민감하게 하려면 0.2로, 둔감하게 하려면 0.5로 바꿔 실험해 보세요."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 7 ----------
  {"id":"p7","num":"PROJECT 7","title":"거리 재기 — ToF 레이저","accent":"#06B6D4",
   "subtitle":"VL53L1X로 빛의 '비행시간'을 이용해 4cm~4m 거리를 정밀하게 잰다.",
   "goals":["ToF 센서의 원리(빛의 왕복시간)를 안다.","거리값(mm)을 읽어 cm로 환산한다.","측정값을 막대로 시각화한다."],
   "why":"로봇의 충돌 회피, 자동문, 주차 보조가 모두 거리 센서로 작동합니다. '빛으로 거리를 잰다'는 물리를 직접 만져봅니다.",
   "sections":[
     {"title":"핵심 개념 & 코드","items":[
       {"type":"concept","items":[
         {"t":"ToF","d":"Time of Flight. 쏜 빛이 되돌아오는 시간 × 빛의 속도 ÷ 2 = 거리."},
         {"t":"ranging 모드","d":"1=단거리(빠름), 2=중거리, 3=장거리. 용도에 맞게 선택."},
       ]},
       {"type":"callout","kind":"info","title":"라이브러리 필요","html":"<code>VL53L1X</code> 라이브러리를 피코에 올린 뒤 실행하세요."},
       code("snippets/p7_tof.py","프로젝트 7 — ToF로 거리 측정 + 막대 시각화"),
     ]},
     {"title":"점검","items":[
       {"type":"check","items":[
         {"q":"손을 가까이 대면 막대가 어떻게 되나요?","a":"거리가 줄어 cm가 작아지고, <code>#</code> 막대도 짧아집니다. 거리를 길이로 '보이게' 만든 것입니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 8 ----------
  {"id":"p8","num":"PROJECT 8","title":"온디바이스 AI — 얼굴 인식","accent":"#EF4444",
   "subtitle":"HuskyLens로 클라우드 없이 보드 위에서 얼굴을 인식하고, 낯선 사람을 경보한다.",
   "goals":["AI 카메라로 얼굴을 학습·인식한다.","ID 0(미등록)과 등록 얼굴을 구분한다(분류).","시간 임계값으로 오탐을 줄인다."],
   "why":"AI가 꼭 거대한 서버에만 있는 건 아닙니다. 손바닥만 한 카메라가 '직접' 판단하는 엣지 AI를 체험하며, 분류와 임계값이라는 AI의 기본기를 익힙니다.",
   "sections":[
     {"title":"준비 — 2인 1팀 운영","items":[
       {"type":"callout","kind":"tip","title":"역할을 나누면 쉬워요",
        "html":"한 명은 Thonny에서 <b>코드 담당</b>, 한 명은 HuskyLens 본체 버튼으로 <b>얼굴 학습(learning) 담당</b>. HuskyLens를 [Face Recognition] 모드로 두고 우리 팀 얼굴을 ID 1·2로 등록하세요. 학습한 ID는 기기에 저장돼 다음 시간에도 재사용됩니다."},
       {"type":"callout","kind":"info","title":"연결·라이브러리","html":"HuskyLens를 I2C(SDA=GP20, SCL=GP21)로 연결하고, <code>huskylib.py</code> 라이브러리를 피코에 올립니다. 함수명(<code>requestAll</code> 등)은 사용하는 라이브러리에 맞춰 확인하세요."},
     ]},
     {"title":"전체 코드","items":[
       code("snippets/p8_huskylens.py","프로젝트 8 — 얼굴 인식 + 낯선 사람 경보"),
     ]},
     {"title":"실수 & 점검","items":[
       {"type":"mistakes","items":[
         {"sym":"등록한 사람도 ID 0으로 나와요","cause":"학습이 제대로 안 됐거나 조명이 어둡다.","fix":"밝은 곳에서 정면 얼굴로 다시 학습시키세요. HuskyLens 화면에 이름표(ID)가 떠야 정상."},
       ]},
       {"type":"check","items":[
         {"q":"경보까지 5초를 기다리는 이유는?","a":"스쳐 지나간 얼굴까지 경보하면 오탐이 많습니다. '5초 이상 지속'이라는 임계값으로 진짜 상황만 거릅니다."},
       ]},
     ]},
   ]},

  # ---------- 프로젝트 9 ----------
  {"id":"p9","num":"PROJECT 9","title":"캡스톤 — AI 새 모이통","accent":"#D97706",
   "subtitle":"서보 제어(P9)와 얼굴 인식(P8)을 합쳐, 침입자를 감지하면 뚜껑을 닫는 완성작.",
   "goals":["서보모터를 PWM 펄스폭으로 제어한다.","앞의 AI 인식과 액추에이터를 하나로 결합한다.","9개 프로젝트를 하나의 작품으로 수렴시킨다."],
   "why":"흩어져 배운 센서·AI·구동을 '하나의 문제'로 묶는 캡스톤입니다. 감지→판단→행동의 완결 루프를 직접 만들며, 진짜 메이커가 됩니다.",
   "sections":[
     {"title":"1) 서보 다루기","items":[
       {"type":"concept","items":[
         {"t":"PWM 50Hz","d":"서보는 20ms 주기 신호를 받는다 → <code>servo.freq(50)</code>."},
         {"t":"펄스폭=각도","d":"보통 0.5ms~2.5ms 펄스가 0~180도에 대응."},
       ]},
       code("snippets/p9_servo.py","프로젝트 9-A — 서보 각도 제어"),
     ]},
     {"title":"2) 캡스톤 합치기","items":[
       {"type":"dig","title":"감지 → 판단 → 행동 루프",
        "html":"<b>감지</b>: HuskyLens가 대상의 ID를 읽는다 → <b>판단</b>: ID 0(미등록)=침입자(다람쥐) → <b>행동</b>: 서보로 뚜껑을 닫는다. 안전하면 다시 연다. 이 단순한 루프가 모든 자동화 기계의 본질입니다."},
       code("snippets/p9_capstone.py","프로젝트 9-B — AI 새 모이통(캡스톤)"),
       {"type":"callout","kind":"tip","title":"우리만의 캡스톤으로 바꾸기",
        "html":"'다람쥐 차단'을 '등록된 사람만 서랍 열기', '특정 색이 보이면 분리수거함 회전' 등으로 바꿔보세요. 감지·판단·행동만 갈아끼우면 무한히 응용됩니다."},
     ]},
     {"title":"점검","items":[
       {"type":"check","items":[
         {"q":"뚜껑이 너무 많이/적게 닫혀요","a":"<code>CLOSED_ANGLE</code> 값(예: 120)을 줄이거나 늘려 실제 뚜껑 구조에 맞춥니다."},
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
<tr><td><b>BME688</b> 환경센서</td><td>P2·P3·(P6)</td><td><a class="ilink" href="https://www.devicemart.co.kr/goods/view?no=13923765" target="_blank" rel="noopener">디바이스마트</a></td><td>2만~3만원대</td></tr>
<tr><td><b>HuskyLens</b> AI 카메라</td><td>P8·P9</td><td><a class="ilink" href="https://www.icbanq.com/P010372732" target="_blank" rel="noopener">아이씨뱅큐·11번가</a></td><td>약 78,000원</td></tr>
<tr><td><b>서보모터(SG90)</b>·점퍼선</td><td>P9</td><td>디바이스마트·아무 곳</td><td>2,000~3,000원</td></tr>
<tr><td>VL53L1X 거리센서 <span class="opt">(선택)</span></td><td>P7</td><td><a class="ilink" href="https://www.eleparts.co.kr/goods/brand?brand_code=7919" target="_blank" rel="noopener">엘레파츠 Pimoroni관</a> / 일반 호환모듈</td><td>5,000~2만원</td></tr>
<tr><td>ICM20948 9축 IMU <span class="opt">(선택)</span></td><td>P6</td><td>엘레파츠 / 일반 호환모듈</td><td>1.5만~2.5만원</td></tr>
</tbody></table></div>'''},
       {"type":"callout","kind":"warn","title":"Pimoroni 전용 센서 2종 주의",
        "html":"VL53L1X·ICM20948의 Pimoroni '브레이크아웃 가든' 정품은 국내 재고가 들쭉날쭉합니다. 엘레파츠 Pimoroni관 주문 또는 <b>일반 호환모듈</b>로 대체하면 점퍼선 배선만 추가됩니다. 두 센서는 P6·P7에만 쓰여 입문~AI(P1~5, P8~9)에는 영향이 없습니다."},
     ]},
     {"title":"예산 — 15팀(30명) 기준","items":[
       {"type":"concept","items":[
         {"t":"입문 세트 (P1~4)","d":"피코+Explorer Base+BME688 ≈ <b>6만~7만원/팀</b>"},
         {"t":"핵심 세트 (P1~5·P8·9)","d":"+HuskyLens+서보 ≈ <b>13만원/팀</b>"},
         {"t":"풀세트 (P1~9)","d":"+VL53L1X+IMU ≈ <b>15만~18만원/팀</b>"},
         {"t":"15팀 핵심 세트 총액","d":"약 <b>195만원</b> (HuskyLens 15대 보유 시 약 78만원 절감)"},
       ]},
       {"type":"callout","kind":"tip","title":"알뜰 운영 팁",
        "html":"① HuskyLens는 P8 진입 시점에만 배포 ② VL53L1X·IMU는 시연용 2~3대만 ③ 단체 구매 시 디바이스마트/아이씨뱅큐 견적 문의 ④ 급하지 않으면 AliExpress 직구로 Explorer Base·센서 30~40% 절감(배송 2~3주)."},
       {"type":"linkbtn","label":"원전: Arm University · RPi-Pico-projects-for-schools (무료)","href":"https://github.com/arm-university/RPi-Pico-projects-for-schools"},
     ]},
   ]},
]

# ===================================================================
#  추가 CSS (부록 표) — 기본 디자인 시스템에 덧댐
# ===================================================================
EXTRA_CSS = '''
.proc-wrap{max-width:760px;overflow-x:auto;margin:14px 0;}
.proc{width:100%;border-collapse:collapse;font-size:13.5px;}
.proc th,.proc td{border-bottom:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;}
.proc th{background:var(--code-bg);font-weight:700;font-size:12.5px;color:#55524c;}
.proc td b{font-weight:700;}
.opt{font-size:11px;color:#a08;background:#fbeef6;border-radius:5px;padding:0 6px;margin-left:3px;}
'''

# ===================================================================
#  HTML 템플릿 (2026-vibe-pico의 디자인 시스템을 계승)
# ===================================================================
TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<title>피코 2 WH로 만드는 AI·IoT 9 프로젝트</title>
<meta name="description" content="Arm Education의 Raspberry Pi Pico Projects for Schools를 Pico 2 WH + Pimoroni Explorer Base 기준으로 한국어화한 교재 — 버튼·센서·데이터·IoT·상태기계·AI 얼굴인식·캡스톤까지 복사해 바로 쓰는 MicroPython 코드 모음.">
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
.hero p{font-size:15.5px;color:var(--muted);margin:0 0 22px;max-width:660px;}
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
.step-head{font-size:14.5px;margin:22px 0 10px;max-width:720px;}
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
.check-list li:before{content:"\2610";position:absolute;left:6px;top:6px;font-size:16px;color:var(--muted);}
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
.steps li span{color:#55524c;font-size:13.5px;}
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
      <p>Arm Education의 <b>Raspberry Pi Pico Projects for Schools</b>(16~18세)를 <b><span class="pico-accent">Pico 2 WH</span> + Pimoroni Explorer Base</b> 기준으로 한국어화한 교재예요. 버튼·센서·데이터 분석·IoT·상태기계, 그리고 <b>온디바이스 AI 얼굴 인식</b>과 캡스톤(AI 새 모이통)까지 — 모든 코드를 <b>복사해 바로 실행</b>할 수 있습니다. 🌈</p>
      <div class="stats">
        <div class="stat"><b>/*NCH*/</b>개 프로젝트</div>
        <div class="stat"><b>/*NCODE*/</b>개 코드 블록</div>
        <div class="stat"><b>나선형</b> 커리큘럼</div>
      </div>
    </header>
    /*MAIN*/
    <footer>
      Raspberry Pi Pico 2 WH · Pimoroni Explorer Base · MicroPython · Thonny<br>
      원전: <a class="ilink" href="https://github.com/arm-university/RPi-Pico-projects-for-schools" target="_blank" rel="noopener">Arm University — RPi-Pico-projects-for-schools</a> (자유 라이선스) · 한국어 각색본은 연수·수업에 자유롭게 활용하세요.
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
    const text=code?code.textContent:'';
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
print(f"생성 완료 · 프로젝트 {len([c for c in CHAPTERS if c['id'].startswith('p')])}개 · 코드 블록 {n_code}개")
