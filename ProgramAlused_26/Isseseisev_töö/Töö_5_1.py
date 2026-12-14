from minu_moodul_2 import *   # impordime oma mooduli

# Ülesanne 1. Lihtsad aritmeetilised tehted
print("Ülesanne 1")
print(arithmetic(6, 3, "/"))     # 2.0
print(arithmetic(6, 3, "%"))     # Tundmatu tehe
print(arithmetic(10, 4, "+"))    # 14


# Ülesanne 11. Pangahoius

def bank(a:float, years:int)-> float:
    for i in range(years):
        a *= 1.10
        return a