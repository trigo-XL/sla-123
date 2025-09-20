def verificar_ingressos():
  """
  Verifica se o número de alunos, monitores e convidados se encaixa 
  no limite de ingressos e convidados.
  """
  try:
    alunos = int(input("Digite o número de alunos: "))
    monitores = int(input("Digite o número de monitores: "))
    convidados = int(input("Digite o número de convidados: "))

    total_pessoas = alunos + monitores + convidados
    total_ingressos = 100
    limite_convidados = 20

    if convidados > limite_convidados:
      print("Atenção: O número de convidados excede o limite de 20.")
    elif total_pessoas > total_ingressos:
      print("Atenção: O número total de pessoas excede a capacidade de 100 ingressos.")
    else:
      print("Tudo certo! O número de pessoas está dentro do limite e todos podem ser acomodados.")
      
  except ValueError:
    print("Entrada inválida. Por favor, digite apenas números inteiros.")

# Chama a função para executar o programa
verificar_ingressos()