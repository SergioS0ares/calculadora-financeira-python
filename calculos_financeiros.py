# calculos_financeiros_interativo.py
# Este script calcula VF e VP e permite ao utilizador inserir os seus próprios dados,
# guardando todos os resultados num ficheiro CSV.

import csv
import os # Usaremos esta biblioteca para verificar se o ficheiro CSV já existe

# --- Funções de Cálculo ---

def calcular_vf(vp, i, n):
    """Calcula o Valor Futuro (VF) com base no VP, taxa (i) e período (n)."""
    return vp * (1 + i) ** n

def calcular_vp(vf, i, n):
    """Calcula o Valor Presente (VP) com base no VF, taxa (i) e período (n)."""
    return vf / (1 + i) ** n

# --- Função para Guardar os Resultados ---

def salvar_csv(dados):
    """Guarda uma linha de dados num ficheiro CSV."""
    nome_ficheiro = 'resultados_financeiros.csv'
    
    # Verifica se o ficheiro existe para decidir se escreve o cabeçalho
    ficheiro_existe = os.path.exists(nome_ficheiro)
    
    # 'a' significa 'append' (adicionar ao final do ficheiro)
    # newline='' evita linhas em branco no CSV
    with open(nome_ficheiro, mode='a', newline='', encoding='utf-8') as arquivo_csv:
        # Define os nomes das colunas
        cabecalho = ['Tipo_Calculo', 'Valor_Presente_R$', 'Valor_Futuro_R$', 'Taxa_Anual_%', 'Periodo_Anos']
        writer = csv.DictWriter(arquivo_csv, fieldnames=cabecalho)
        
        if not ficheiro_existe:
            writer.writeheader()  # Escreve o cabeçalho apenas se o ficheiro for novo
            
        writer.writerow(dados)
    print(f"\n Resultado guardado com sucesso em '{nome_ficheiro}'")

# --- Menu Principal do Programa ---

while True: # Loop infinito que mantém o menu a funcionar
    print("\n--- Calculadora de Engenharia Econômica ---")
    print("Escolha uma opção:")
    print("1. Executar Cenário 1 da Tarefa (Calcular VF)")
    print("2. Executar Cenário 2 da Tarefa (Calcular VP)")
    print("3. Calcular Valor Futuro (VF) com novos dados")
    print("4. Calcular Valor Presente (VP) com novos dados")
    print("5. Sair")

    escolha = input("Digite o número da sua escolha: ")

    if escolha == '1':
        print("\n--- Executando Cenário 1 (Tarefa) ---")
        vp = 5000.00
        taxa = 0.12
        periodo = 4
        vf = calcular_vf(vp, taxa, periodo)
        print(f"Resultado: O Valor Futuro (VF) é R$ {vf:.2f}")
        salvar_csv({'Tipo_Calculo': 'VF (Tarefa)', 'Valor_Presente_R$': f'{vp:.2f}', 'Valor_Futuro_R$': f'{vf:.2f}', 'Taxa_Anual_%': taxa * 100, 'Periodo_Anos': periodo})

    elif escolha == '2':
        print("\n--- Executando Cenário 2 (Tarefa) ---")
        vf = 18000.00
        taxa = 0.10
        periodo = 6
        vp = calcular_vp(vf, taxa, periodo)
        print(f"Resultado: O Valor Presente (VP) é R$ {vp:.2f}")
        salvar_csv({'Tipo_Calculo': 'VP (Tarefa)', 'Valor_Presente_R$': f'{vp:.2f}', 'Valor_Futuro_R$': f'{vf:.2f}', 'Taxa_Anual_%': taxa * 100, 'Periodo_Anos': periodo})

    elif escolha == '3':
        print("\n--- Calcular VF (Novos Dados) ---")
        try:
            vp = float(input("Digite o Valor Presente (VP): "))
            taxa_percentual = float(input("Digite a taxa de juros anual (%): "))
            periodo = int(input("Digite o período em anos: "))
            taxa = taxa_percentual / 100
            vf = calcular_vf(vp, taxa, periodo)
            print(f"Resultado: O Valor Futuro (VF) é R$ {vf:.2f}")
            salvar_csv({'Tipo_Calculo': 'VF (Personalizado)', 'Valor_Presente_R$': f'{vp:.2f}', 'Valor_Futuro_R$': f'{vf:.2f}', 'Taxa_Anual_%': taxa_percentual, 'Periodo_Anos': periodo})
        except ValueError:
            print("Erro: Por favor, insira apenas números válidos.")

    elif escolha == '4':
        print("\n--- Calcular VP (Novos Dados) ---")
        try:
            vf = float(input("Digite o Valor Futuro (VF): "))
            taxa_percentual = float(input("Digite a taxa de juros anual (%): "))
            periodo = int(input("Digite o período em anos: "))
            taxa = taxa_percentual / 100
            vp = calcular_vp(vf, taxa, periodo)
            print(f"Resultado: O Valor Presente (VP) é R$ {vp:.2f}")
            salvar_csv({'Tipo_Calculo': 'VP (Personalizado)', 'Valor_Presente_R$': f'{vp:.2f}', 'Valor_Futuro_R$': f'{vf:.2f}', 'Taxa_Anual_%': taxa_percentual, 'Periodo_Anos': periodo})
        except ValueError:
            print("Erro: Por favor, insira apenas números válidos.")
    
    elif escolha == '5':
        print("A sair do programa. Até logo!")
        break # Quebra o loop e encerra o programa

    else:
        print("Opção inválida. Por favor, tente novamente.")