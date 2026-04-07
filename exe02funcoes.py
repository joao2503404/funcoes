def soma_imposto(valorcompra, juros):
    ValorFinal = valorcompra + (juros * 100)
    
    return ValorFinal


ValorCompra = int (input("valor compra: "))
ValorJuros = float (input("juros: "))
resultado = soma_imposto(ValorCompra, ValorJuros)
print(f"valor final: {resultado:.2f}")