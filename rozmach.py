print("Wylosuję teraz liczbę od 1 do 10, Twoim zadaniem będzie zgadnąć jaką liczbę wylosowałem")
import random
a=random.randint(1,10)
print("Żeby nie było zbyt łatwo, masz tylko 3 szanse! :)", "ale żeby nie było zbyt trudno, będę Ci podpowiadał")
i=1 #próba
while i<4:
    strzal = int(input("To jaki masz pomysł?"))
    if i<3:
        if strzal<a:
           print("Za mało! Jeszcze tylko", 3-i,"próby/próba.")
        elif strzal>a:
            print("Za dużo! Jeszcze tylko", 3-i, "prób/próba.")
        else:
            print("Udało się! Zgadłeś za", i, "razem.")
            break
    else:
        if strzal<a:
           print("Za mało! Koniec zabawy. Poprawna odpowiedz to", a)
        elif strzal>a:
            print("Za dużo! Koniec zabawy. Poprawna odpowiedz to", a)
        else:
            print("Udało się! Jak to mówią: rzutem na taśmę...")
    i+=1
#trutututu sprwadzanie co ten git śledzi


