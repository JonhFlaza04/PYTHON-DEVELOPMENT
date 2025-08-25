#PESO
  #ALTURA
  #IDADE
  #TEM PESO MINIMO PARA DOAR
  #TEM IDADE MINIMA PARA DOAR

print('Cadastro de doadores de sangue')
nome = input('por favor, digite seu nome completo: ')
peso = float(input('Por favor informe seu peso em Kg: '))
altura = int(input('por favor, informe sua altura em cm: '))
ano_nascimento = int(input('Por favor, informe sua data de nascimento: '))

idade = 2022 - ano_nascimento
tem_peso_minimo = peso > 50
tem_idade_minima = idade >=16

texto_saida = f'\t NOME: {nome}\n\tPESO: {peso} kg\n\t ALTURA: {altura} cm\n\t IDADE: {idade} TEM PESO MINIMO PARA DOAR: {tem_peso_minimo} \n\t TEM IDADE MINIMA PARA DOAR: {tem_idade_minima}'

print(texto_saida)