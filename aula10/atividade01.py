saldo = 1000   


try:   
    saque = float(input(f" = O seu saldo é de R$:{saldo} =  \n | Qual valor deseja sacar? | \n: "))
    valor_final = saldo - saque
    print(f"Saque de R$:{saque} realizado com sucesso!\nO Saldo atual da sua conta é de {valor_final}")
except (ValueError, TypeError):
    print("Infore um número!")
except KeyboardInterrupt:
    print("Operação cancelada pelo usuário")
finally:
    print("Programa encerrado")
