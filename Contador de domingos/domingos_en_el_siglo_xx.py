import datetime

suma_domingos=0
for año in range(1901, 2001):
    for mes in range(1,13):
        if (resultado := (datetime.date(año, mes, 1).weekday())) == 6:
            suma_domingos+=1

print("La cantidad de domingos en el primer día del mes es:", suma_domingos)