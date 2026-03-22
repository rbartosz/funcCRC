def CRC(wiadomosc, dzielnik):
    dzielnik = str(dzielnik)
    wiadomosc = str(wiadomosc)
    dlugoscDzielnika = len(dzielnik)
    dlugoscWiadomosci = len(wiadomosc)
    for i in range(dlugoscDzielnika-1):
        wiadomosc += "0"
    list_wiadomosc = list(wiadomosc)

    for i in range(0, dlugoscWiadomosci):
        if list_wiadomosc[i] == "1":
            for j in range(dlugoscDzielnika):
                if list_wiadomosc[i+j] == dzielnik[j]:
                    list_wiadomosc[i+j] = "0"
                else:
                    list_wiadomosc[i+j] = "1"

    kod_crc = "".join(list_wiadomosc)[-(dlugoscDzielnika-1):]
    return kod_crc

program_on = True
while program_on:
    wiadomosc_usera = input("Wprowadź wiadomość: ")
    dzielnik_usera = input("Wprowadź dzielnik: ")
    if wiadomosc_usera == "q" or dzielnik_usera == "q":
        program_on = False
    else:
        crc_usera = CRC(wiadomosc_usera, dzielnik_usera)
        print(f"Kod CRC: {crc_usera}")

