# โค้ดเดิม...
def say_hello(name):
   # โค้ดเดิม...
   print(f"Goodbye, {name} from {config.APP_NAME}!") # แก้ไขเป็น 'Goodbye'
print(f"Today is {now.strftime('%Y-%m-%d')}.")
def say_hello(name):
   now = datetime.datetime.now() # เพิ่มบรรทัดนี้
   print(f"Hello, {name} from {config.APP_NAME}!")
   print(f"Today is {now.strftime('%Y-%m-%d')}.") # เพิ่มบรรทัดนี้

# ... โค้ดเดิม
