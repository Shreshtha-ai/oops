class Time:
    def __init__(self,hours,minutes):
        self.hours = hours
        self.minutes = minutes
    
    def __add__(self,other):
        total_minutes = self.minutes + other.minutes
        extra_hours = total_minutes//60
        remaining_minutes = total_minutes %60

        total_hours = self.hours+other.hours+extra_hours
        return Time(total_hours,remaining_minutes)

    def __str__(self):
        return f"{self.hours}hours {self.minutes}minutes"



t1 = Time(2,45)
t2 = Time(1,30)

t3 = t1+ t2

print(t3)
