x = float(input("Coordenada x: "))
y = float(input("Coordenada y: "))
epsilon = float(input("Tolerância :"))

if epsilon < 0:
    print("Erro: a tolerância não pode ser negativa")
else:

    x_e_zero = abs(x) <= epsilon
    y_e_zero = abs(y) <= epsilon

    if x_e_zero and y_e_zero:
        print("O ponto está na Origem")
    elif y_e_zero:
        print("O ponto está sobre o Eixo X")
    elif x_e_zero:
        print("O ponto está sobre o Eixo Y")
    elif x > 0 and y > 0:
        print("O ponto está no 1º Quadrante")
    elif x < 0 and y > 0:
        print("O ponto está no 2º Quadrante")
    elif x < 0 and y < 0:
        print("O ponto está no 3º Quadrante")
    else:
        print("O ponto está no 4º Quadrante")