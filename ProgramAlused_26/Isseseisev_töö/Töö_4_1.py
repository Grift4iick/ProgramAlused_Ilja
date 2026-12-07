# Impordime random mooduli, et saaks luua juhuslikke arve
import random

# Peamine tsükkel - kordub seni, kuni kasutaja sisestab "q"
while True:
    # Kuvame taseme valiku menüü (\n teeb reavahetuse)
    print("\nValige tase \n1 - Tase 1 \n2 - Tase 2 \n3 - Tase 3 \nq - välju")
    # Küsime kasutajalt taset
    # strip() eemaldab tühikud, lower() teeb kõik tähed väikesteks
    tase = input("Sisesta valik: ").strip().lower()

    # Kui kasutaja sisestas "q", lõpetame programmi
    if tase == "q":
        print("Head aega! 👋")
        break  # break väljub while-tsüklist

    # ================= TASE 1 =================
    elif tase == "1":
        # Kuvame 1. taseme ülesanded
        print("Valige ülesanne \n2.3 \n3 \nq - välju")
        # Küsime, millist ülesannet kasutaja soovib
        ul = input("Sisesta ülesande number: ").strip().lower()

        # Väljumine ka ülesande valikust
        if ul == "q":
            print("Head aega! 👋")
            break

        # ---------- 2.3. Vanused 🎂 ----------
        elif ul == "2.3":
            # Loome tühja loendi vanuste jaoks
            vanused = []

            # Lisame loendisse 10 juhuslikku vanust vahemikus 1-100
            for i in range(10):
                vanused.append(random.randint(1, 100))

            # Kuvame kogu loendi
            print("Vanuste loend:", vanused)
            # max() leiab suurima väärtuse
            print("Suurim vanus:", max(vanused))
            # min() leiab väikseima väärtuse
            print("Väikseim vanus:", min(vanused))
            # sum() liidab kõik väärtused kokku
            print("Kogusumma:", sum(vanused))
            # Keskmine = summa jagatud arvude kogusega
            # round(..., 2) ümardab kahe komakohani
            print("Keskmine:", round(sum(vanused) / len(vanused), 2))

        # ---------- 3. Tärnide lintdiagramm ⭐ ----------
        elif ul == "3":
            # Loendur, mis näitab, mitu arvu on juba sisestatud
            i = 0
            # Tühi loend arvude jaoks
            arvud = []

            # Küsime arve seni, kuni neid on 6
            while i < 6:
                # f-string lisab teksti sisse arvu järjekorranumbri
                # int() muudab sisestatud teksti täisarvuks
                sisend = int(input(f"{i + 1}. Sisesta number: "))
                # Lisame arvu loendi lõppu
                arvud.append(sisend)
                # Suurendame loendurit ühe võrra
                i += 1

            # Käime läbi kõik arvud ja joonistame iga arvu jaoks tärnirea
            for arv in arvud:
                # "*" * arv kordab tärni nii mitu korda, kui suur on arv
                print("*" * arv)

        # Kui sisestati vale ülesande number
        else:
            print("Sellist ülesannet ei ole!")

    # ================= TASE 2 =================
    elif tase == "2":
        # Kuvame 2. taseme ülesanded
        print("Valige ülesanne \n2.1 \n7 \nq - välju")
        # Küsime ülesande numbrit
        ul = input("Sisesta ülesande number: ").strip().lower()

        # Väljumine ka ülesande valikust
        if ul == "q":
            print("Head aega! 👋")
            break

        # ---------- 2.1. Nimed 👥 ----------
        elif ul == "2.1":
            # Tühi loend nimede jaoks
            nimed = []

            # Küsime kasutajalt viis nime
            for i in range(5):
                nimi = input("Sisesta nimi: ")
                # Lisame nime loendi lõppu
                nimed.append(nimi)

            # sorted() kuvab nimed tähestiku järjekorras,
            # aga algne loend jääb muutmata
            print("Nimed tähestiku järjekorras:", sorted(nimed))
            # [-1] annab loendi viimase elemendi
            print("Viimasena lisatud nimi:", nimed[-1])

            # Nimede muutmine ✍️
            # Küsime, kas kasutaja soovib nime muuta
            võimalus = input("Kas soovid mõnda nime muuta? (jah/ei): ").strip().lower()

            if võimalus == "jah":
                print("Eemaldame indeksi järgi")
                # Küsime, mitmendat nime muuta (1-5)
                nr = int(input("Sisesta indeksi number (1-5): "))

                # Kontrollime, kas number on lubatud vahemikus
                if 1 <= nr <= len(nimed):
                    # pop() eemaldab elemendi
                    # nr - 1, sest loendi indeksid algavad nullist
                    nimed.pop(nr - 1)
                    print("Nimekiri pärast eemaldamist:", nimed)

                    # Küsime uut nime
                    nimi = input("Sisesta uus nimi: ")

                    # isalpha() kontrollib, kas nimes on ainult tähed
                    if nimi.isalpha():
                        # insert() lisab nime samale kohale tagasi
                        nimed.insert(nr - 1, nimi)
                        print("Nimekiri pärast lisamist:", nimed)
                    else:
                        print("Uus nimi peab sisaldama ainult tähti.")
                else:
                    # Number ei olnud vahemikus 1-5
                    print("Vale indeks.")

            elif võimalus == "ei":
                # Kasutaja ei soovinud midagi muuta
                print("Nimekiri jäi muutmata:", nimed)
            else:
                # Kasutaja sisestas midagi muud kui jah/ei
                print("Vale sisend. Nimekiri jäi muutmata:", nimed)

        # ---------- 7. Sorteerimine 📊 ----------
        elif ul == "7":
            # Tühi loend arvude jaoks
            arvud = []

            # Küsime kasutajalt viis arvu
            for i in range(5):
                arvud.append(int(input("Sisesta arv: ")))

            # Kuvame algse loendi
            print("Algne loend:", arvud)

            # Küsime sorteerimise suunda
            suund = input("Kuidas sorteerida? \nk - kasvavalt \nl - kahanevalt \nSisesta valik: ")

            if suund == "k":
                # key=abs sorteerib absoluutväärtuse järgi (miinust arvestamata)
                print("Kasvavalt ⬆️:", sorted(arvud, key=abs))
            elif suund == "l":
                # reverse=True pöörab järjekorra ümber (suuremast väiksemani)
                print("Kahanevalt ⬇️:", sorted(arvud, key=abs, reverse=True))
            else:
                print("Vale valik!")

        # Kui sisestati vale ülesande number
        else:
            print("Sellist ülesannet ei ole!")

    # ================= TASE 3 =================
    elif tase == "3":
        # ---------- 9. Nime kontroll 👤 ----------
        # Küsime kasutaja nime
        nimi = input("Sisesta oma nimi: ")

        # while not kordab küsimist seni, kuni nimes on ainult tähed ✔️
        while not nimi.isalpha():
            print("Nimes tohivad olla ainult tähed!")
            nimi = input("Sisesta oma nimi: ")

        # capitalize() teeb esimese tähe suureks, ülejäänud väikeseks 😊
        print("Tere,", nimi.capitalize() + "!")

        # Eesti keele täishäälikud
        taishaalikud = "aeiouõäöü"
        # Loendurid täis- ja kaashäälikute jaoks
        tais = 0
        kaas = 0

        # Käime läbi kõik nime tähed
        # lower() on vajalik, et ka suured tähed loetaks õigesti
        for taht in nimi.lower():
            # Kui täht on täishäälikute hulgas, suurendame täishäälikute loendurit
            if taht in taishaalikud:
                tais += 1
            # Muul juhul on see kaashäälik
            else:
                kaas += 1

        # len() annab nime pikkuse ehk tähtede arvu
        print("Tähti kokku:", len(nimi))
        print("Täishäälikuid:", tais)
        print("Kaashäälikuid:", kaas)

        # set() eemaldab korduvad tähed,
        # sorted() paneb need tähestiku järjekorda 🔤
        print("Unikaalsed tähed:", sorted(set(nimi.lower())))

    # Kui sisestati vale taseme number
    else:
        print("Vale valik! Sisesta 1, 2, 3 või q.")
  