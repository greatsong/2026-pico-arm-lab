# 프로젝트 9-B · 캡스톤 — 'AI 새 모이통'
# 앞 프로젝트를 모두 합친다: HuskyLens(AI·P8)로 침입자(다람쥐=미등록)를
# 감지하면 서보(P9)로 모이통 뚜껑을 닫는다.
from huskylib import HuskyLensLibrary
from machine import Pin, PWM
from utime import sleep

husky = HuskyLensLibrary("I2C")
servo = PWM(Pin(0)); servo.freq(50)
led = Pin("LED", Pin.OUT)

def lid(deg):                                  # 뚜껑 각도 제어
    servo.duty_ns(int(500000 + (deg / 180) * 2000000))

OPEN_ANGLE, CLOSED_ANGLE = 0, 120
lid(OPEN_ANGLE)                                # 평소엔 열어둠
print("AI 새 모이통 작동 시작 — 등록된 새(ID 1,2)만 환영, 미등록은 차단")

while True:
    results = husky.requestAll()
    intruder = any(obj.ID == 0 for obj in results)   # 미등록 = 침입자(다람쥐)

    if intruder:
        print("🐿️ 침입자 감지 → 모이통 닫기")
        lid(CLOSED_ANGLE)
        led.on()
    else:
        lid(OPEN_ANGLE)                              # 안전하면 다시 열기
        led.off()

    sleep(0.5)
