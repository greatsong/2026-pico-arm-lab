# 프로젝트 9-A · 액추에이터 — 서보모터 각도 제어
# 서보는 PWM '펄스폭'으로 각도를 정한다(보통 0.5ms~2.5ms = 0~180도).
from machine import Pin, PWM
from utime import sleep

servo = PWM(Pin(0))        # Explorer Base의 GP0 (브레드보드/그로브)
servo.freq(50)             # 서보 표준 주파수 = 50Hz (20ms 주기)

def set_angle(deg):
    # 0~180도를 펄스폭(나노초)으로 변환
    pulse_ns = int(500000 + (deg / 180) * 2000000)
    servo.duty_ns(pulse_ns)

while True:
    set_angle(0);   sleep(1)   # 0도
    set_angle(90);  sleep(1)   # 90도(가운데)
    set_angle(180); sleep(1)   # 180도
