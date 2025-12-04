def binario_para_decimal(binario):

    if len(binario) == 1:
        return int(binario)
    
    primeiro_digito = int(binario[0])
    resto = binario[1:]
    potencia = len(binario) - 1
    return primeiro_digito * (2 ** potencia) + binario_para_decimal(resto)

pergunta_usuario = input("Digite um número binário (ex: 1010): ")
resultado = binario_para_decimal(pergunta_usuario)
print(f"O número {pergunta_usuario} em binário é {resultado} em decimal.")
