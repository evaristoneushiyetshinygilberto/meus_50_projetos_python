"""
Criação de uma calculdora básica para realizar uma operação 
Projeto Criado por Evaristo N. Gilberto
Criado dia 10-10-2023
Versão: 1.0
Objetivo: Criar uma calculadora simples que realiza operações 
matemáticas básicas entre dois números: soma, subtração, multiplicação e divisão
Passo a passo da lógica:
1.	Solicitar dois números ao usuário
2.	Perguntar qual operação ele deseja realizar
3.	Verificar qual operação foi escolhida usando if
4.	Executar a operação correspondente
5.	Exibir o resultado formatado
"""
def calculadora(): 
     # definir uma função chamada calculdora
     # solicitar o primeiro e o segundo número

     numero1= float(input("Digite o primeiro número:"))
     numero2= float (input("Digite o segundo número:"))
     # escolher a operação desejada
     operacao=input("Escolha a operação desejada(+,-,*,/):")
     # Verificar a operação escolhida e executar
     if operacao=="+":
          resultado= numero1+ numero2

     elif operacao=="-":
          resultado= numero1-numero2

     elif operacao== "*":
          resultado= numero1*numero2
     elif operacao== "/":
          #Verificar se o diviseur é diferente de zero
          if numero2 !=0:
            resultado= numero1/numero2
          else:
               return "Erro: divisão por zero"
     else:
          return "Operação invalida"
     return f" Resultado:{resultado}"
# chamar a função e exibir o resultado
print(calculadora())


    
          

    
