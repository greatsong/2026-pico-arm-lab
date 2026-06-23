# 프로젝트 3-B · 데이터 과학(분석)
# ※ 이 코드는 '피코'가 아니라 'PC의 파이썬(Jupyter/IDLE)'에서 실행한다.
#    먼저 environment.csv 를 피코에서 PC로 내려받아 같은 폴더에 둔다.
#    설치: pip install pandas matplotlib
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("environment.csv")     # 표로 읽어들이기

print(df.describe())                    # 평균·최솟값·최댓값 요약 통계

# 시간에 따른 온도 변화 그래프
df.plot(x="count", y="temperature", marker="o")
plt.title("Temperature over 60 seconds")
plt.xlabel("seconds")
plt.ylabel("temperature (C)")
plt.grid(True)
plt.show()
