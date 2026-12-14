def tervita(nimi: str):
    """
    Funktsioon tervitab kasutajat nime järgi.
    nimi: str - kasutaja nimi
    """
    print(f"Tere, {nimi}!")

def summa(a: int, b: int) -> int:
    """
    Funktsioon tagastab kahe arvu summa.
    a: int - esimine arv
    b: int - teine arv
    return: int - kahe arvu summa
    """
    summa=a+b
    return summa

def summa_ja_korrutis(a: float, b: float) -> tuple:
    """
    Funktsioon tagastab kahe arvu summa ja korrutise.
    a: int - esimine arv
    b: int - teine arv
    return: tuple - kahe arvu summa ja korrutis
    """
    summa = a + b
    korrutis = a * b
    return summa, korrutis

KÄIBEMAKS=0.24
def arvuta_käibemaks() -> float:
    """
    Funktsioon tagastab hind käibemaksuga.
    return: float - käibemaksu määr
    """
    hind=float(input("Sisesta hind: "))
    hind_käibemaksuga=hind*(1+KÄIBEMAKS)
    return hind_käibemaksuga
#anonüümsed funktsioonid ehk lambda funktsioonid
arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

def faktorial(n: int) -> int:
    """
    Funktsioon tagastab  arvu n faktoriaali.
    n: int - rav, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n < 0:
        raise ValueError("Faktoraal on defineeritud ainult mittnegaiivsete arvude jaoks.")
    tulemus = 1
    for i in range(2, n + 1):
        tulemus *= i
        return tulemus