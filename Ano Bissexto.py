dia = int(input("Dia: "))
mes = int(input("Mês: "))
ano = int(input("Ano: "))
if ano % 400 == 0:
    bissexto = True
elif ano % 100 == 0:
    bissexto = False
elif ano % 4 == 0:
    bissexto = True
else:
    bissexto = False
dias_no_mes = 0

match mes:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        dias_no_mes = 31
    case 4 | 6 | 9 | 11:
        dias_no_mes = 30
    case 2:
        if bissexto:
            dias_no_mes = 29
        else:
            dias_no_mes = 28
    case _:
        print("Data inválida: o mês", mes, "não existe (use 1 a 12)")
if dias_no_mes != 0:
    if ano < 1:
        print("Data inválida: o ano tem de ser maior ou igual a 1")
    elif dia < 1 or dia > dias_no_mes:
        print("Data inválida: o mês", mes, "de", ano, "tem", dias_no_mes, "dias")
    else:
        print(f"Data válida: {dia:02d}/{mes:02d}/{ano}")
        if bissexto:
            print("O ano", ano, "é bissexto")
        else:
            print("O ano", ano, "não é bissexto")