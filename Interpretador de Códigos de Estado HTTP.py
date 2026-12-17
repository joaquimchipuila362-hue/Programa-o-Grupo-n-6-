codigo = int(input("Digite o código HTTP: "))

match codigo:
   
    case 200:
        print("200 - OK: pedido feito com sucesso")
    case 301:
        print("301 - Moved Permanently: página movida para outro endereço")
    case 403:
        print("403 - Forbidden: acesso proibido")
    case 404:
        print("404 - Not Found: página não encontrada")
    case 500:
        print("500 - Internal Server Error: erro interno do servidor")
    case 503:
        print("503 - Service Unavailable: serviço indisponível")

    case c if c >= 100 and c <= 199:
        print(c, "- Informativo (1xx)")
    case c if c >= 200 and c <= 299:
        print(c, "- Sucesso (2xx)")
    case c if c >= 300 and c <= 399:
        print(c, "- Redirecionamento (3xx)")
    case c if c >= 400 and c <= 499:
        print(c, "- Erro do Cliente (4xx)")
    case c if c >= 500 and c <= 599:
        print(c, "- Erro do Servidor (5xx)")
    case _:
        print(codigo, "- Código inválido")