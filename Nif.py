nif = input("Digite o NIF: ").strip()
if len(nif) != 9:
    print("NIF inválido: tem de ter exatamente 9 caracteres")
elif not nif.isdigit():
    print("NIF inválido: só pode ter dígitos (0-9)")
else:
    prefixo = nif[0:2]
    tipo = None

    match prefixo:
        case "45":
            tipo = "Pessoa singular não residente"
        case "70" | "74" | "75":
            tipo = "Herança indivisa"
        case "71":
            tipo = "Não residente coletivo sujeito a retenção na fonte"
        case "72":
            tipo = "Fundo de investimento"
        case "77":
            tipo = "Atribuição oficiosa de NIF"
        case "78":
            tipo = "Atribuição oficiosa a não residente (NIF de IVA)"
        case "79":
            tipo = "Regime excecional (Expo 98)"
        case p if p[0] == "1" or p[0] == "2" or p[0] == "3":
            tipo = "Pessoa singular"
        case p if p[0] == "5":
            tipo = "Pessoa coletiva (empresa)"
        case p if p[0] == "6":
            tipo = "Administração pública"
        case p if p[0] == "8":
            tipo = "Empresário em nome individual"
        case p if p[0] == "9":
            tipo = "Pessoa coletiva irregular, condomínio ou outros"
        case _:
            print("NIF inválido: prefixo", prefixo, "não corresponde a nenhum tipo")
    if tipo is not None:
        soma = (int(nif[0]) * 9 + int(nif[1]) * 8 + int(nif[2]) * 7 +
                int(nif[3]) * 6 + int(nif[4]) * 5 + int(nif[5]) * 4 +
                int(nif[6]) * 3 + int(nif[7]) * 2)

        resto = soma % 11

        if resto == 0 or resto == 1:
            esperado = 0
        else:
            esperado = 11 - resto

        ultimo = int(nif[8])

        print("Tipo:", tipo)
        if ultimo == esperado:
            print("NIF válido!")
        else:
            print("NIF inválido: o último dígito devia ser", esperado, "mas é", ultimo)