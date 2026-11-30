minutes = int(input("Dəqiqəni daxil edin: "))

hours = minutes // 60
remaining_minutes = minutes % 60

print("Saat:", hours)
print("Dəqiqə:", remaining_minutes)