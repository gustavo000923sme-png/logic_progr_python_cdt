'''
                                     🧼🛀Como Lavar o Cabelo🧼🛀
Para lavar o cabelo é necessário seguir alguns passos. Primeiro, pegue os itens que você vai precisar: shampoo, condicionador,
toalha, pente e ir para o banheiro. Em seguida, abra o chuveiro e molhe todo o cabelo com água morna. Depois, aplique uma 
quantidade adequada de shampoo na palma da mão e massageie o couro cabeludo com as pontas dos dedos, fazendo movimentos circulares.
Em seguida, enxágue o cabelo completamente para remover todo o shampoo. Depois, aplique o condicionador no comprimento e nas pontas
do cabelo, evitando a raiz. Deixe o condicionador agir por alguns minutos e depois enxágue novamente. Enquanto você enxágua, use um
pente de dentes largos para desembaraçar o cabelo suavemente, começando pelas pontas e subindo até a raiz. Após enxaguar, retire o
excesso de água do cabelo apertando suavemente com as mãos. Em seguida, use uma toalha de algodão para secar o cabelo, evitando esfregar
o cabelo para não danificar os fios. Por fim, finalize o processo aplicando um leave-in ou óleo capilar para proteger e dar brilho ao 
cabelo. Agora você pode pentear e estilizar o cabelo como deseja, aproveitando a sensação de limpeza e cuidado com os fios.
'''

def lavar_cabelo(tempo_condicionador):
    print('\n--- PASSO A PASSO ---')
    print('1. Pegue os itens necessários: shampoo, condicionador, toalha, pente e vá para o banheiro.')
    print('2. Abra o chuveiro e molhe todo o cabelo com água morna.')
    print('3. Aplique shampoo na palma da mão e massageie o couro cabeludo com as pontas dos dedos.')
    print('4. Enxágue o cabelo completamente para remover todo o shampoo.')
    print('5. Aplique o condicionador no comprimento e nas pontas do cabelo, evitando a raiz.')
    print('6. Deixe o condicionador agir por alguns minutos e depois enxágue novamente.')
    print('7. Enquanto enxágua, use um pente de dentes largos para desembaraçar o cabelo suavemente.')
    print('8. Após enxaguar, retire o excesso de água do cabelo apertando suavemente com as mãos.')
    print('9. Use uma toalha de algodão para secar o cabelo, evitando esfregar para não danificar os fios.')
    print('10. Finalize aplicando um leave-in ou óleo capilar para proteger e dar brilho ao cabelo.')


    if tempo_condicionador == "1":
        resultado = 'Seu cabelo foi lavado rapidamente, está limpo e pronto para pentear!'
    else:
        resultado = 'Seu cabelo recebeu um cuidado completo, está super hidratado e pronto para pentear!'

    return resultado


print("Escolha o tempo de ação do condicionador no banho:")
print("1 - Deixar agir por pouco tempo (Banho rápido)")
print("2 - Deixar agir por alguns minutos (Cuidado completo)")

opcao = input("Digite o número da opção (1 ou 2): ")

status_do_cabelo = lavar_cabelo(opcao)

print("\nResultado:")
print(status_do_cabelo)
