class Monitor:
    def measure(self):
        pass

class AgencyA(Monitor):
    def measure(self):
        return 460

class AgencyB(Monitor):
    def measure(self):
        return 450

class AgencyC(Monitor):
    def measure(self):
        return 470

a = AgencyA()
b = AgencyB()
c = AgencyC()
sum = a.measure() + b.measure() + c.measure()

average = sum/3
print(average)


class AQI:
    def __init__(self,value):
        self.value = value
    
    def __add__(self,other):
        return self.value + other.value

aqi1 = AQI(430)
aqi2 = AQI(440)

sum = aqi1 + aqi2

print(sum)

