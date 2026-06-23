# 프로젝트 7 · 물리 실험 — ToF 레이저로 거리 재기
# VL53L1X: 빛이 물체까지 왕복하는 '비행시간(Time of Flight)'으로 거리 측정.
# ※ vl53l1x.py 라이브러리를 피코에 올린 뒤 실행한다(책 GitHub에 포함).
from machine import I2C, Pin
from vl53l1x import VL53L1X
import time

# Explorer Base의 I2C 핀(SDA=20, SCL=21)
i2c = I2C(0, sda=Pin(20), scl=Pin(21), freq=100000)
distance = VL53L1X(i2c)         # ToF 센서 시작

while True:
    mm = distance.read()        # 거리(mm)
    cm = mm / 10
    bar = "#" * int(cm)         # 거리를 막대로 시각화
    print("{:6.1f} cm  {}".format(cm, bar))
    time.sleep(0.05)
