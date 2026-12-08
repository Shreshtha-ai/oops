class Email:
    def send(self):
        print("Email sent")
    def log(self):
        print("Email logged")
class SMS:
    def send(self):
        print("SMS sent")
    def log(self):
        print("SMS logged")
class NotificationApp:
    def send(self):
        print("App notification sent")
        
        
def notify(obj):
    obj.send()
    obj.log()
    print("Notification completed")
    
notifications = [Email(), SMS(), NotificationApp()]
for n in notifications:
 notify(n)
 print("----------") 