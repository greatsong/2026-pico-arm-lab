# 프로젝트 2 · I2C 센서 + 화면
# BME688 센서로 온도·습도·기압을 읽어 Explorer Base의 LCD에 표시한다.
# 화면 글꼴은 영문/숫자만 지원하므로 라벨은 영어로 쓴다.
from breakout_bme68x import BreakoutBME68x
from pimoroni_i2c import PimoroniI2C
from picographics import PicoGraphics, DISPLAY_PICO_EXPLORER
import time

display = PicoGraphics(display=DISPLAY_PICO_EXPLORER)
i2c = PimoroniI2C(sda=20, scl=21)          # Explorer Base의 I2C 핀
bme = BreakoutBME68x(i2c, address=0x76)    # 센서 주소 0x76

BLACK = display.create_pen(0, 0, 0)
WHITE = display.create_pen(255, 255, 255)
CYAN  = display.create_pen(0, 200, 255)

while True:
    # 센서는 값 7개를 한 번에 돌려준다 → 앞 4개만 사용
    temperature, pressure, humidity, gas, *_ = bme.read()

    display.set_pen(BLACK)
    display.clear()                         # 화면 지우기
    display.set_pen(CYAN)
    display.text("ENVIRONMENT", 10, 10, scale=2)
    display.set_pen(WHITE)
    display.text("Temp {:.1f} C".format(temperature), 10, 50, scale=3)
    display.text("Humi {:.0f} %".format(humidity), 10, 100, scale=3)
    display.text("Pres {:.0f} hPa".format(pressure / 100), 10, 150, scale=2)
    display.update()                        # 화면 갱신

    print(temperature, humidity, pressure)  # 셸에도 출력
    time.sleep(1)
