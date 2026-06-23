# 프로젝트 8 · 온디바이스 AI — HuskyLens 얼굴 인식 + 경보
# HuskyLens를 I2C로 연결(Explorer Base SDA=20, SCL=21).
# 먼저 HuskyLens 본체에서 [Face Recognition] 모드로 우리 팀 얼굴을 '학습(learning)'시킨다.
# ※ HuskyLens MicroPython 라이브러리(huskylib.py)를 피코에 올린 뒤 실행.
from huskylib import HuskyLensLibrary
from machine import Pin
import time

husky = HuskyLensLibrary("I2C")
led = Pin("LED", Pin.OUT)
led.off()

UNKNOWN_LIMIT = 5          # 미등록 얼굴이 5초 이상 보이면 경보
time_unknown = None        # 미등록 얼굴을 처음 본 시각

print("얼굴 인식을 시작합니다. (ID 0 = 미등록 / ID 1,2... = 등록된 사람)")

while True:
    results = husky.requestAll()       # 화면에서 인식된 모든 대상
    seen_unknown = False
    for obj in results:
        if obj.ID == 0:                # 0 = 학습되지 않은 얼굴
            seen_unknown = True
        else:
            print("✅ 등록된 사용자 — ID", obj.ID)
            led.off()
            time_unknown = None

    if seen_unknown:                   # 낯선 얼굴이 보이는 동안
        if time_unknown is None:
            time_unknown = time.time()
        elif time.time() - time_unknown >= UNKNOWN_LIMIT:
            print("⚠️ 낯선 사람을 5초 이상 감지 — 경보!")
            led.on()
            time_unknown = None
    else:
        time_unknown = None

    time.sleep(0.2)
