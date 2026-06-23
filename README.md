# 피코 2 WH로 만드는 AI·IoT 9 프로젝트 🤖

Arm Education의 **[Raspberry Pi Pico Projects for Schools](https://github.com/arm-university/RPi-Pico-projects-for-schools)** (16~18세, 9개 프로젝트)를
**Raspberry Pi Pico 2 WH + Pimoroni Pico Explorer Base** 기준으로 한국어화한 교재 사이트입니다.

`2026-vibe-pico`의 '바이브 피지컬 코딩' 디자인 시스템을 그대로 계승했습니다.

## 구성

| | 프로젝트 | 핵심 |
|---|---|---|
| START | 시작하기 | 펌웨어·Explorer Base·도구 |
| P1 | 입력→상태→출력 | 버튼·LED·상태 변수 |
| P2 | 환경 데이터 표시 | I2C 센서·LCD |
| P3 | 환경 데이터 분석 | CSV·Pandas·Matplotlib |
| P4 | IoT의 'I' | 와이파이·HTTP·JSON |
| P5 | 유한상태기계(FSM) | 상태·전이·골격 채우기 |
| P6 | 움직임 감지 | 9축 IMU |
| P7 | 거리 재기 | ToF 레이저 |
| P8 | 온디바이스 AI | HuskyLens 얼굴 인식 |
| P9 | 캡스톤 | AI 새 모이통 |
| 부록 A | 구매처·예산 | 국내 조달·15팀 견적 |

## 빌드

```bash
python3 build_site.py    # snippets/*.py 를 읽어 index.html 생성
```

생성된 `index.html`을 브라우저로 열면 됩니다. (정적 사이트, 의존성 없음)

## 폴더 구조

```
build_site.py      # 사이트 생성기 (콘텐츠 + 디자인 시스템)
snippets/          # 복사하면 그대로 도는 MicroPython 코드
  p1_button_led.py … p9_capstone.py
index.html         # 빌드 결과 (배포물)
favicon.svg
```

## 하드웨어

- Raspberry Pi **Pico 2 WH** (헤더 납땜본)
- **Pimoroni Pico Explorer Base** (LCD·버튼·스피커·모터·브레드보드)
- BME688 환경센서 · HuskyLens AI 카메라 · 서보모터
- (선택) VL53L1X 거리센서 · ICM20948 9축 IMU
- 펌웨어: **Pimoroni MicroPython (RP2350 / Pico 2 W 빌드)** — 일반 MicroPython 아님

구매처·예산은 사이트의 **부록 A** 참고.

## 라이선스

원전(Arm University)은 자유 라이선스로 공개돼 있으며, 본 한국어 각색본은 연수·수업에 자유롭게 활용할 수 있습니다.
