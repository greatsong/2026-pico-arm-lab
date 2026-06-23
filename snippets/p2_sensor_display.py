# 프로젝트 2 · 환경 데이터 표시
# BME688로 온도·습도·기압·공기질을 읽어 Explorer Base LCD에 표시한다.
# (LCD 글꼴은 영문/숫자만 지원 → 라벨은 영어, 한글은 주석·셸에)
import time
from breakout_bme68x import BreakoutBME68X        # 클래스명 끝이 대문자 X
from pimoroni_i2c import PimoroniI2C
from pimoroni import PICO_EXPLORER_I2C_PINS
from picographics import PicoGraphics, DISPLAY_PICO_EXPLORER

# 하드웨어 설정
display = PicoGraphics(display=DISPLAY_PICO_EXPLORER)
i2c = PimoroniI2C(**PICO_EXPLORER_I2C_PINS)        # Explorer의 I2C 핀(=20,21)
bme = BreakoutBME68X(i2c, address=0x76)            # 센서 주소 0x76

# 펜(색) 만들기
BLUE  = display.create_pen(0, 0, 255)
WHITE = display.create_pen(255, 255, 255)

while True:
    # 센서는 값 7개를 튜플로 반환 → 앞 4개만 사용(*_ 로 나머지 버림)
    temperature, pressure, humidity, gas_resistance, *_ = bme.read()

    display.set_pen(BLUE)
    display.clear()                                # 파란 배경으로 지우기
    display.set_pen(WHITE)
    display.text("Temp {:.1f} C".format(temperature), 10, 20, 200, 3)
    display.text("Humi {:.0f} %".format(humidity), 10, 80, 200, 3)
    display.text("Air  {} ohm".format(int(gas_resistance)), 10, 140, 200, 2)
    display.update()                               # 화면 갱신(필수!)

    print(temperature, humidity, pressure, gas_resistance)   # 셸 출력
    time.sleep(1)
