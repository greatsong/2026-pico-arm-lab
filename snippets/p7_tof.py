# 프로젝트 7 · 물리 실험 — ToF 레이저로 거리 재기
# VL53L1X: 빛이 왕복하는 '비행시간(Time of Flight)'으로 4cm~4m 거리 측정
# ※ VL53L1X 라이브러리를 피코에 올린 뒤 실행한다.
import VL53L1X
from pimoroni_i2c import PimoroniI2C
import time

i2c = PimoroniI2C(sda=20, scl=21)
tof = VL53L1X.VL53L1X(i2c)
tof.open()
tof.start_ranging(1)        # 1 = 단거리(빠르고 정확), 2 = 중거리, 3 = 장거리

while True:
    distance = tof.get_distance()      # 단위: mm
    cm = distance / 10
    bar = "#" * int(cm)                # 거리를 막대로 시각화
    print("{:5.1f} cm  {}".format(cm, bar))
    time.sleep(0.1)
