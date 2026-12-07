class SoilSensor:
    def collect_Data(self):
        print("collected soil ph data")

class TemperatureSensor:
    def collect_Data(self):
        print("collected temeprature data")

class HumiditySensor:
    def collect_Data(self):
        print("collected humidity data")

def monitor_farm(device):
    device.collect_Data()

s = SoilSensor()
t = TemperatureSensor()
h = HumiditySensor()

a = [s,t,h]
for devices in a:
    monitor_farm(devices)
