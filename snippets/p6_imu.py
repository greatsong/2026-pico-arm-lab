# 프로젝트 6 · 센서 융합 — 9축 IMU로 움직임/기울기 읽기
# ICM20948: 가속도 3축 + 자이로 3축 + 지자기 3축
# ※ 라이브러리(breakout_icm20948)가 펌웨어에 없으면, 해당 .py를 피코에 올린다.
from breakout_icm20948 import BreakoutICM20948
from pimoroni_i2c import PimoroniI2C
import time

i2c = PimoroniI2C(sda=20, scl=21)
imu = BreakoutICM20948(i2c)

while True:
    data = imu.read()                 # 딕셔너리로 반환
    ax, ay, az = data["accel"]        # 가속도(중력 포함)
    gx, gy, gz = data["gyro"]         # 회전 속도

    # 보드를 어느 쪽으로 기울였는지 간단 판별
    if ax > 0.3:
        tilt = "오른쪽으로 기울임"
    elif ax < -0.3:
        tilt = "왼쪽으로 기울임"
    else:
        tilt = "수평"

    print("accel x={:.2f} y={:.2f} z={:.2f}  →  {}".format(ax, ay, az, tilt))
    time.sleep(0.2)
