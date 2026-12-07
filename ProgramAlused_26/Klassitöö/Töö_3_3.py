print("Valige programm \n 3 \n 4 \5")
valik = input("Sisesta programmi number 3-5: ")
# Ülesanne 3

# if valik == '3':
#     print("*** Arvu numbrid ***")   #oli " ' praegu " "  
#     print()
#     while True:
#         try:
#             arv = abs(int(input("Sisesta täisarv => ")))   #oli  (int  praegu  (int)
#             break
#         except ValueError:                                #oli ValueError praegu ValueError:
#             print("See ei ole täisarv")
#     if arv == 0:                                          #oli = 0:  pregu  == 0:
#         print("Nulliga pole mõtet midagi teha")
#     else:
#         kogus = 0
#         summa = 0                                         #oli == 0  praegu = 0
#         b = arv
#         suurim=0
#         while b > 0:
#             number = b % 10
#             summa += number                                #oli =+  praegu +=
#             kogus += 1
#             b = b // 10                                    #lisa tab
#             if number>suurim:
#                 suurim=number
#         print("Arvus on", kogus, "numbrit")                #lisa , pärast "kogus"
#         print("Numbrite summa:", summa)
#         print("Suurim number:", suurim)                    #lisa print("Suurim number:", suurim)


    # Ülesanne 4
print("*** Arvu uurimine ***")
print()
while True:                                                   #lisa :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))          #Lisa )
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:                                                # oli "0":  praegu 0:
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0                                              # oli == 0  praegu  = 0
    while b > 0:
        number = b % 10                                     # oli / praeg %
        summa += number
        if number > suurim:
            suurim = number
        b = b // 10
    print("Numbrite summa:", int(summa))                          #Lisa ,
    print("Suurim number:", int(suurim))
    if summa%3==0:
        print("Numbrite summa on 3+ga jaguv")
    else:
        print("Numbrite summa ei ole 3-ga jaguv")
    print()
    tagurpidi = 0
    b = arv
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")


        # Ülesanne 5

print("*** Arvude mäng ***")
print()
# ------------------------------------------------------------------

while True:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break                      # õige sisestus – väljume tsüklist
    except ValueError:
        print("See ei ole täisarv")
# ------------------------------------------------------------------
if a == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    # --------------------------------------------------------------
    
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c = b = a
    paaris = 0
    paaritu = 0
    while b > 0:
        if b % 2 == 0:
            paaris += 1
        else:
            paaritu += 1
        b = b // 10
    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()
    # --------------------------------------------------------------
    
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b = 0
    while a > 0:
        number = a % 10
        a = a // 10
        b = b * 10
        b += number
    print("*Pööratud* arv", b)
    print()
    # --------------------------------------------------------------
   
    print("Kontrollime Syracuse’i hüpoteesi")
    print()
    loendur=0
    suurim=0
    if c % 2 == 0:
        print(f"{c}, - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c}, - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")                    
    while c != 1:
        loendur += 1
        if c > suurim:
            suurim = c
        if c % 2 == 0:
            c = c / 2
        else:
            c = (3 * c + 1) / 2
        samme += 1
        if c > suurim:
            suurim = c
        print(int(c), end=" ")
    print()
    print("Teoreem on tõestatud")
    print("Samme:", loendur)
    print("Suurim arv jadas:", int(suurim))