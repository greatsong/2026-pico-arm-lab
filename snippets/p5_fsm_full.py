# 프로젝트 5-B · 소셜미디어 사용시간 모니터 (FSM 완성본)
# 버튼 A/B/X = SNS 3종 선택(디지털), 포텐셔미터 = 사용시간(아날로그), Y = 확인.
# 한 주기(period)마다 한 줄씩 socialmedia.csv 에 기록 → PC에서 Pandas로 분석.
from pimoroni import Button
from picographics import PicoGraphics, DISPLAY_PICO_EXPLORER
from machine import ADC, Pin
from time import sleep

display = PicoGraphics(display=DISPLAY_PICO_EXPLORER)
WIDTH, HEIGHT = display.get_bounds()

button_a = Button(12); button_b = Button(13)
button_x = Button(14); button_y = Button(15)
pot = ADC(Pin(26))                       # 포텐셔미터 = ADC0(GP26)

def map_value(v, in_min, in_max, out_min, out_max):   # 범위 변환(아두이노 map)
    return int((v - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

def show(text, x, y, color=(255, 255, 255), size=2):
    display.set_pen(display.create_pen(*color))
    display.text(text, x, y, WIDTH, size)
    display.update()

FILENAME = "socialmedia.csv"
START, WAITING, ENTERING = 0, 1, 2
state = START
period = 0
MAXCOUNTER = 15           # 테스트용 15초(실제로는 60*15 = 15분)

# [이름, 선택여부, x, y]
social_media = [["YouTube", False, 20, 20],
                ["Facebook", False, 20, 200],
                ["Pinterest", False, 140, 20]]

while True:
    if state == START:
        counter = 0
        display.set_pen(display.create_pen(0, 0, 0)); display.clear()
        show("Press Y to start", 60, 100)
        if button_y.is_pressed:
            state = WAITING
        with open(FILENAME, "w") as f:        # 헤더 새로 쓰기
            f.write("period,YouTube,Facebook,Pinterest,time_spent\n")
        sleep(0.2)

    elif state == WAITING:
        display.set_pen(display.create_pen(0, 0, 0)); display.clear()
        show("Waiting...", 60, 100)
        show("{} s".format(MAXCOUNTER - counter), 60, 140)
        counter += 1; sleep(1)
        if counter >= MAXCOUNTER:
            counter = 0; state = ENTERING

    elif state == ENTERING:
        display.set_pen(display.create_pen(0, 0, 0)); display.clear()
        for sm in social_media:               # 선택된 건 초록, 아니면 빨강
            color = (0, 255, 0) if sm[1] else (255, 0, 0)
            show(sm[0], sm[2], sm[3], color)
        if button_a.is_pressed: social_media[0][1] = not social_media[0][1]
        if button_b.is_pressed: social_media[1][1] = not social_media[1][1]
        if button_x.is_pressed: social_media[2][1] = not social_media[2][1]
        sleep(0.2)

        pot_minutes = map_value(pot.read_u16(), 0, 65535, 0, 15)
        show("{} minutes".format(pot_minutes), 60, 150, (0, 0, 255))
        show("Confirm (Y)", 140, 200)
        if button_y.is_pressed:
            period += 1
            with open(FILENAME, "a") as f:    # 한 줄 추가
                f.write("{},{},{},{},{}\n".format(
                    period, social_media[0][1], social_media[1][1],
                    social_media[2][1], pot_minutes))
            state = WAITING
