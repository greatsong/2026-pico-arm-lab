# 프로젝트 9-B · 캡스톤 '새 vs 다람쥐 자동 모이통'
# ※ 책은 이 코드를 일부러 비워두고 '문제 분해 + FSM 설계'만 줍니다.
#    아래는 그 설계를 코드로 구현한 '한 가지 예시'입니다.
# HuskyLens를 [Object Recognition] 모드로: ID 1 = 새, ID 2 = 다람쥐 로 학습.
# 새 → 서보로 모이통 열기(먹이),  다람쥐 → 부저로 쫓기.
from huskylensPythonLibrary import HuskyLensLibrary
from machine import Pin, PWM
from utime import sleep, ticks_ms, ticks_diff

husky = HuskyLensLibrary("I2C")
servo = PWM(Pin(15)); servo.freq(50)        # 모이통 뚜껑 서보
buzzer = PWM(Pin(14)); buzzer.freq(500)     # 다람쥐 쫓는 부저

def feeder(open_):                          # 뚜껑 열기/닫기
    servo.duty_ns(2000000 if open_ else 1000000)

def buzz(on):
    buzzer.duty_u16(2000 if on else 0)

IDLE, FEEDING, SCARING = 0, 1, 2
state = IDLE
FEED_MS, SCARE_MS = 4000, 2000              # 먹이 4초, 쫓기 2초
t0 = 0

feeder(False); buzz(False)
print("AI 모이통 작동 — 새(ID1)는 환영, 다람쥐(ID2)는 차단")

while True:
    result = husky.command_request()
    ids = [obj[4] for obj in result]        # 인식된 물체들의 ID

    if state == IDLE:
        if 1 in ids:                        # 새 감지
            print("🐦 새 감지 → 먹이 주기")
            feeder(True); t0 = ticks_ms(); state = FEEDING
        elif 2 in ids:                      # 다람쥐 감지
            print("🐿️ 다람쥐 감지 → 쫓기")
            buzz(True); t0 = ticks_ms(); state = SCARING

    elif state == FEEDING:
        if ticks_diff(ticks_ms(), t0) > FEED_MS:
            feeder(False); state = IDLE     # 다시 닫고 대기

    elif state == SCARING:
        if ticks_diff(ticks_ms(), t0) > SCARE_MS:
            buzz(False); state = IDLE       # 부저 끄고 대기

    sleep(0.2)
