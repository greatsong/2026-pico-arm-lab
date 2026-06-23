# 프로젝트 3-A · 데이터 과학(수집)
# 센서값을 문자열로 이어붙여(concatenate) CSV 파일로 피코에 저장한다.
import time
from breakout_bme68x import BreakoutBME68X
from pimoroni_i2c import PimoroniI2C
from pimoroni import PICO_EXPLORER_I2C_PINS

i2c = PimoroniI2C(**PICO_EXPLORER_I2C_PINS)
bme = BreakoutBME68X(i2c, address=0x76)

with open("environment.csv", "w") as f:
    f.write("count,temperature,pressure,humidity\n")    # 헤더(열 이름)
    for count in range(60):                             # 60초 동안 1초마다
        temperature, pressure, humidity, *_ = bme.read()
        line = "{},{:.2f},{:.2f},{:.2f}".format(
            count, temperature, pressure, humidity)
        print(line)                                     # 진행 확인
        f.write(line + "\n")                            # 한 줄 저장
        time.sleep(1)

print("environment.csv 저장 완료! Thonny에서 PC로 내려받아 분석하세요.")
