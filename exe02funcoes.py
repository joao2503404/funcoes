def soma_imposto(valorcompra, juros):
    CompraJuros = valorcompra * (juros / 100)

    ValorFinal = valorcompra + CompraJuros
    
    return ValorFinal


ValorCompra = int (input("valor compra: "))
ValorJuros = float (input("juros: "))
resultado = soma_imposto(ValorCompra, ValorJuros)
print(f"valor final: {resultado:.2f}")