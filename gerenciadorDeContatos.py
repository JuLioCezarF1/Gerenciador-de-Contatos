import os
import time 

lista_contatos = [
    {'nome': 'Júlio Cézar', 'telefone': '81995426089', 'email': 'juliocezarctt@gmail.com'},
    {'nome': 'Ana Luiza','telefone': '81985143084', 'email': 'AnaLuiza23@gmail.com'}
]

def limpar_texto():
    os.system('cls')

def exibir_nome_programa():
    print('''*𝖦𝖾𝗋𝖾𝗇𝖼𝗂𝖺𝖽𝗈𝗋 𝖽𝖾 𝖢𝗈𝗇𝗍𝖺𝗍𝗈𝗌*''')

def exibir_menu():
    print('--- Gerenciamento de contatos ---')
    print('1. Adicionar Contato')
    print('2. Listar Contatos')
    print('3. Buscar Contato')
    print('4. Sair')
    print('----------------------------------')
    
def escolher_Opcao():
    try:
       escolha_Usuario = int(input('Escolha uma opção: '))
       return escolha_Usuario
    except ValueError:
       return 0
   
def voltar_ao_menu():
    input('Digite ENTER para voltar ao menu principal: ')

def adicionar_Contatos():
    limpar_texto()
    print('--- Digite os campos para adicionar o contato ---')
    nome_contato_novo = input('Digite o nome do contato: ')
    telefone_contato_novo = input('Digite o telefone do contato: ')
    email_contato_novo = input('Digite o email do contato: ')
    novo_contato = {'nome': nome_contato_novo, 'telefone': telefone_contato_novo, 'email': email_contato_novo}
    lista_contatos.append(novo_contato)
    exibir_texto('Contato salvo')
    voltar_ao_menu()
    
def listar_Usuarios():
    limpar_texto()
    exibir_texto('Exibindo usuários')
    for i in lista_contatos:
        print(f'Nomes cadastrados no gerenciador: {i['nome']}')
    voltar_ao_menu()
    
    
        

def finalizar_App():
    limpar_texto()
    exibir_texto('Finalizando app')
    time.sleep(1)

def exibir_texto(texto):
    print(f'\n--- {texto} ---')

def buscar_Contato():
    limpar_texto()
    buscando_contato = input('Digite o contato desejado: ').strip().lower()

    if not buscando_contato:
        print('Digite algo no campo')
        return
    
    resultados_encontrados = []
    for contato in lista_contatos:
        if buscando_contato in contato['nome'].lower():
            resultados_encontrados.append(contato)
    
    if resultados_encontrados:
        exibir_texto('Contatos Encontrados')
        for contato in resultados_encontrados:
            print(f"Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")
    else:
        exibir_texto(f'Nenhum contato encontrado com o termo {buscando_contato}.')
    voltar_ao_menu()
    
        
def main():
    limpar_texto()
    exibir_nome_programa()
    
    while True:
        exibir_menu()
        escolha = escolher_Opcao()
        if escolha == 1:
            adicionar_Contatos()
        elif escolha == 2:
            listar_Usuarios()
        elif escolha == 3:
            buscar_Contato()
        elif escolha == 4:
            finalizar_App()
            break
        else:
            limpar_texto()
            print('ESCOLHA UMA OPÇÃO VÁLIDA')
    
    limpar_texto()

if __name__ == '__main__':
    main()
    
   
