
# for i in range(5):
#     total_produzido = float(input("Valor total da venda:   "))
#     funcionarios = int(input("Total de funcionário: "))

#     media_por_funcionario = total_produzido / funcionarios
#     print(f"Média por funcionários: {media_por_funcionario:.2f}")


# for com try: Não para de executar , se lança err em y
for i in range(5):
    try:
        total_produzido = float(input("Valor total da venda:   "))
        funcionarios = int(input("Total de funcionário: "))

        media_por_funcionario = total_produzido / funcionarios
        print(f"Média por funcionários: {media_por_funcionario:.2f}")
    except ValueErro/r:
        print("Infore um número válido")
    except ZeroDivisionError:
        print("Funcionário não pode ser ZERO")