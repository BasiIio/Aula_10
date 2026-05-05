# Cálculo de produtividade
# --------------------------   

print(' === Cálculo de Produtividade === ')

try:
    total_produzido = float(input("Valor total da venda:   "))
    funcionarios = int(input("Total de funcionário: "))

    media_por_funcionario = total_produzido / funcionarios
    print(f"Média por funcionários: {media_por_funcionario:.2f}")
except ValueError:
    print("Informe um número válido")