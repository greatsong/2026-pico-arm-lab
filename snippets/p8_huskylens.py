# 프로젝트 8 · 온디바이스 AI — HuskyLens 얼굴 인식 (기본)
# ★ 책 그대로: 라이브러리 huskylensPythonLibrary.py 를 피코에 올린 뒤 사용.
#   HuskyLens 본체를 [Face Recognition] 모드로 두고 우리 얼굴을 ID 1,2... 로 학습.
from huskylensPythonLibrary import HuskyLensLibrary
import time

husky = HuskyLensLibrary("I2C")          # I2C로 연결
print(husky.command_request_knock())     # "Knock knock" 나오면 연결 성공

# 감지된 얼굴 ID에 따라 처리
def faceDetected(faceId):
    if faceId == 0:                      # 0 = 학습 안 된(미등록) 얼굴
        print("미등록 얼굴!")
    elif faceId == 1:
        print("안녕하세요, 등록 사용자 1")
    elif faceId == 2:
        print("안녕하세요, 등록 사용자 2")
    else:
        print("새로 학습 중인 얼굴입니다")

while True:
    result = husky.command_request()     # 인식된 얼굴들의 리스트(각 5원소)
    if len(result) > 0:                  # 비어있지 않으면 얼굴이 있다는 뜻
        for face in result:
            faceId = face[4]             # 5번째 원소가 얼굴 ID
            faceDetected(faceId)
    time.sleep(1)
