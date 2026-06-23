# 프로젝트 4 · IoT의 'I' — 와이파이 접속 + 인터넷 요청
# 피코 2 W가 와이파이에 붙고, 인터넷에서 현재 시각을 받아온다.
import network
import urequests
import time
from machine import Pin

SSID = "와이파이_이름"          # 본인 와이파이 이름으로 교체
PASSWORD = "와이파이_비밀번호"   # 비밀번호로 교체

led = Pin("LED", Pin.OUT)        # 연결 상태를 LED로 표시

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)   # 단말(STA) 모드
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():          # 붙을 때까지 대기
        print("와이파이 연결 중...")
        time.sleep(0.5)
    print("연결 완료! IP 주소:", wlan.ifconfig()[0])
    led.on()                               # 성공하면 LED 켜기
    return wlan

connect_wifi()

# 인터넷에서 현재 시각(UTC)을 받아오는 공개 API
response = urequests.get("http://worldtimeapi.org/api/timezone/Asia/Seoul")
print("응답 코드:", response.status_code)
data = response.json()                     # JSON → 딕셔너리
print("지금 서울 시각:", data["datetime"])
response.close()                           # 꼭 닫아 메모리 회수
