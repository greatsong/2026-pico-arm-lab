# 프로젝트 5-A · 유한상태기계(FSM) 골격  ※ 주석을 코드로 채워 완성하세요
# 주제: '소셜미디어 사용시간 모니터'
#   START    → 시작 대기
#   WAITING  → 15분이 지나길 기다림
#   ENTERING → 어떤 SNS를 얼마나 썼는지 입력받아 저장

# STATES
START = 0
WAITING = 1
ENTERING = 2
state = START

while True:
    if state == START:
        # 필요한 변수 초기화
        # 만약 Y 버튼이 눌리면 → state = WAITING
        pass
    elif state == WAITING:
        # 시간 카운터 1 증가, 1초 대기
        # 만약 카운터가 15분이면 → state = ENTERING
        pass
    elif state == ENTERING:
        # 버튼으로 SNS 선택, 포텐셔미터로 사용시간 입력
        # 파일에 저장
        # 만약 Y 버튼이 눌리면 → 저장 후 state = WAITING
        pass
