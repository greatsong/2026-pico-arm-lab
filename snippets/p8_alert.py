# 프로젝트 8 (심화) · 낯선 사람 5초 이상 → 경보
# 스쳐가는 오인식을 줄이려고 '시간 임계값(5초)'을 둔다.
from huskylensPythonLibrary import HuskyLensLibrary
from machine import Pin
import time

husky = HuskyLensLibrary("I2C")
led = Pin("LED", Pin.OUT); led.off()

UNKNOWN_TIMESPACE = 5        # 미등록 얼굴 확정까지 기다릴 시간(초)
timeUnknown = None          # 미등록 얼굴을 처음 본 시각

def handle(faceId):
    global timeUnknown
    if faceId == 0:                              # 미등록 얼굴
        if timeUnknown is None:
            timeUnknown = time.time()            # 처음 본 시각 기록
        if time.time() - timeUnknown >= UNKNOWN_TIMESPACE:
            print("⚠️ 낯선 사람 5초 이상 감지 → 경보!")
            led.on()
            timeUnknown = None
    else:                                        # 등록된 얼굴
        print("등록 사용자 ID", faceId)
        led.off()
        timeUnknown = None

print(husky.command_request_knock())
while True:
    result = husky.command_request()
    if len(result) > 0:
        for face in result:
            handle(face[4])
    else:
        timeUnknown = None                       # 아무도 없으면 타이머 리셋
    time.sleep(1)
