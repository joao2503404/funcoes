def valida_string(stg, min = 1, max = 100):
    tamanho = len(stg)
    print(f"quantidade de caracteres:{tamanho} minimo:{min} maximo:{max}")
    if (tamanho >= min and tamanho <= max):
        return True
    else:
        return False
    
    
    

texto_digitado = input("escreva um texto: ")
min_digitado = int(input("escreva a quantidade minima: "))
max_digitado = int(input("escreva a quantidade maxima: "))
resultado = valida_string(texto_digitado, min_digitado, max_digitado)
print(resultado)
    