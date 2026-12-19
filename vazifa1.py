yigindi = 0

while True:
    son = int(input("Sonni kiriting (to'xtatish uchun 0): "))
    if son == 0:
        break  # Nol kiritilsa, sikl to'xtaydi
    yigindi += son  # Sonni yig'indiga qo'shish

# Natijani chiqarish
print(f"Yig'indi: {yigindi}")
