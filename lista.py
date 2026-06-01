# 9. Crie função que receba lista e retorne soma.
def somar_lista(lista):
    total = 0
    for numero in lista:
        total = total + numero
    return total

if __name__ == "__main__":
    minha_lista = []
    
    while True:
        entrada = input("Digite um número (ou 'fim' para encerrar): ")
        if entrada.lower() == 'fim':
            break
        numero_convertido = int(entrada)
        minha_lista.append(numero_convertido)
        
    resultado = somar_lista(minha_lista)

    print(f"Sua lista final foi: {minha_lista}")
    print(f"A soma dos números que você digitou é: {resultado}")