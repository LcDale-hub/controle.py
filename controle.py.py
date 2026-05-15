print('Bem vindo ao seu controle de finanças!')
entrada = float(input('Digite o valor da sua entrada: R$ '))
saida = float(input('Digite o valor da sua saída: R$ '))
saldo = entrada - saida
print(f'Seu saldo hoje é: R$ {saldo:.2f}')

if saldo < 0:
    print('Cuidado! Você está com saldo negativo. Considere revisar seus gastos.')
elif saldo == 0:
    print('Seu saldo está zerado. Tente economizar para criar uma reserva financeira.')
else:
    print('Ótimo! Você está com saldo positivo. Continue assim para alcançar seus objetivos financeiros.')

if entrada > 0 and saida > 0:
    percentual_saida = (saida / entrada) * 100
    print(f'Você gastou {percentual_saida:.2f}% do seu dinheiro de entrada.')