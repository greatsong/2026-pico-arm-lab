# 프로젝트 6 · 원격 데이터 접근 — 9축 IMU(ICM20948)로 움직임 읽기
# ★ 책 그대로: Pimoroni 라이브러리가 이 센서를 (피코에서) 지원하지 않아,
#    레지스터를 직접 다루는 간단한 클래스를 우리가 만든다.
import time
import struct
from machine import I2C, Pin

class ICM20948:
    def __init__(self, i2c, addr=0x68):
        self.i2c = i2c
        self.addr = addr
        # WHO_AM_I 레지스터(0x00)가 0xEA면 정상 연결
        if self._read_byte(0x00) != 0xEA:
            raise RuntimeError("ICM20948 not found at address 0x68")
        self._write_byte(0x06, 0x80)   # 리셋
        time.sleep(0.1)
        self._write_byte(0x06, 0x01)   # 클럭 설정
        self._write_byte(0x07, 0x00)   # 모든 축 켜기

    def _read_byte(self, reg):
        return self.i2c.readfrom_mem(self.addr, reg, 1)[0]

    def _write_byte(self, reg, value):
        self.i2c.writeto_mem(self.addr, reg, bytes([value]))

    def read_accelerometer(self):
        data = self.i2c.readfrom_mem(self.addr, 0x2D, 6)   # 6바이트(x,y,z)
        x, y, z = struct.unpack(">hhh", data)
        return x / 16384, y / 16384, z / 16384             # g 단위로 변환

    def read_gyroscope(self):
        data = self.i2c.readfrom_mem(self.addr, 0x33, 6)
        x, y, z = struct.unpack(">hhh", data)
        return x / 131, y / 131, z / 131                   # dps 단위로

# ----- 사용 예: 가속도로 '흔들림(=변기 물내림 등 이벤트)' 감지 -----
i2c = I2C(0, sda=Pin(20), scl=Pin(21), freq=100000)
imu = ICM20948(i2c)

while True:
    ax, ay, az = imu.read_accelerometer()
    total = (ax * ax + ay * ay + az * az) ** 0.5     # 가속도 크기
    event = "이벤트 감지!" if abs(total - 1.0) > 0.3 else "조용함"
    print("accel x={:.2f} y={:.2f} z={:.2f}  →  {}".format(ax, ay, az, event))
    time.sleep(0.2)
