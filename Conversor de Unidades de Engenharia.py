potencia = ["W", "kW", "HP"]
pressao = ["Pa", "bar", "psi"]
dados = ["MB", "GB", "TB"]
todas = potencia + pressao + dados

valor = float(input("Valor: "))
origem = input("Unidade de origem: ")
destino = input("Unidade de destino: ")

conversao = (valor, origem, destino)

resultado = None

match conversao:
    case (v, "W", "kW"):
        resultado = v / 1000
    case (v, "kW", "W"):
        resultado = v * 1000
    case (v, "W", "HP"):
        resultado = v / 745.7
    case (v, "HP", "W"):
        resultado = v * 745.7
    case (v, "kW", "HP"):
        resultado = v * 1000 / 745.7
    case (v, "HP", "kW"):
        resultado = v * 745.7 / 1000

    case (v, "Pa", "bar"):
        resultado = v / 100000
    case (v, "bar", "Pa"):
        resultado = v * 100000
    case (v, "Pa", "psi"):
        resultado = v / 6894.757
    case (v, "psi", "Pa"):
        resultado = v * 6894.757
    case (v, "bar", "psi"):
        resultado = v * 100000 / 6894.757
    case (v, "psi", "bar"):
        resultado = v * 6894.757 / 100000

    case (v, "MB", "GB"):
        resultado = v / 1024
    case (v, "GB", "MB"):
        resultado = v * 1024
    case (v, "GB", "TB"):
        resultado = v / 1024
    case (v, "TB", "GB"):
        resultado = v * 1024
    case (v, "MB", "TB"):
        resultado = v / (1024 * 1024)
    case (v, "TB", "MB"):
        resultado = v * 1024 * 1024

    case (v, o, d) if o == d and o in todas:
        resultado = v

    case (v, o, d) if o in todas and d in todas:
        print("Erro: não é possível converter", o, "para", d, "(grandezas incompatíveis)")

    case _:
        print("Erro: unidade desconhecida. Use W, kW, HP, Pa, bar, psi, MB, GB ou TB")

if resultado is not None:
    print(valor, origem, "=", resultado, destino)