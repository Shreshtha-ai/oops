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


# class AQI:
#     def __init__(self,value):
#         self.value = value
    
#     def __add__(self,other):
#         return self.value + other.value

# aqi1 = AQI(430)
# aqi2 = AQI(440)

# sum = aqi1 + aqi2

# print(sum)



# class Rule:
#     def apply(self,aqi):
#         return aqi-50
    

# class Policy:
#     def __init__(self):
#         self.rule = Rule()
    
#     def apply_to(self,aqi):
#         for _ in range(3):
#             aqi = self.rule.apply(aqi)
#         return aqi

# p = Policy()
# final_aqi = p.apply_to(500)

# print(final_aqi)

class AQI:
    def __init__(self,aqi):
        self.aqi = aqi
    
    def __str__(self):
        return str(self.aqi*2)
    
    def __repr__(self):
        return str(self.aqi*3)

aqi1 = AQI(200)

print(aqi1)
print(repr(aqi1))





