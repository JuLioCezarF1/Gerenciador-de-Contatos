import os
lista_contatos = [
    {'nome': 'Júlio Cézar', 'telefone': '81995426089', 'email': 'juliocezarctt@gmail.com'},
    {'nome': 'Ana Luiza','telefone': '81985143084', 'email': 'AnaLuiza23@gmail.com'}
]

def limpar_texto():
    os.system('cls')

def exibir_nome_programa():
    print('''𝔾𝕖𝕣𝕖𝕟𝕔𝕚𝕒𝕕𝕠𝕣 𝕕𝕖 𝕔𝕠𝕟𝕥𝕒𝕥𝕠𝕤''')

def exibir_menu():
    print('--- Gerenciamento de contatos ---')
    print('1. Adicionar Contato')
    print('2. Listar Contatos')
    print('3. Buscar Contato')
    print('4. Sair')
    print('----------------------------------')
    
def escolher_Opcao():
    escolha_usuario = int(input('Escolha uma opção: '))
    if escolha_usuario == 1:
        adicionar_Contatos()
    elif escolha_usuario == 2:
        listar_Usuarios()
    elif escolha_usuario == 3:
        buscar_Contato()
    elif escolha_usuario == 4:
        finalizar_App()
    else:
        limpar_texto()
        print('ESCOLHA UMA OPÇÃO VÁLIDA')
        exibir_menu()
        escolher_Opcao()

def adicionar_Contatos():
    print('--- Digite os campos para adicionar o contato ---')
    nome_contato_novo = input('Digite o nome do contato: ')
    telefone_contato_novo = input('Digite o telefone do contato: ')
    email_contato_novo = input('Digite o email do contato: ')
    novo_contato = {'nome': nome_contato_novo, 'telefone': telefone_contato_novo, 'email': email_contato_novo}
    lista_contatos.append(novo_contato)
    exibir_texto('Contato salvo')
    voltar_ao_main()
    

def listar_Usuarios():
    exibir_texto('Exibindo usuários')
    for i in lista_contatos:
        print(f'Nomes cadastrados no gerenciador: {i['nome']}')
    voltar_ao_main()
    
        

def finalizar_App():
    limpar_texto()
    exibir_texto('Finalizando app')

def exibir_texto(texto):
    print(f'\n--- {texto} ---')

def buscar_Contato():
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
    voltar_ao_main()
    
        
def voltar_ao_main():
    input('\nAperte uma tecla para voltar ao menu principal: ')
    limpar_texto()
    main()

def main():
    exibir_menu()
    escolher_Opcao()

if __name__ == '__main__':
    main()
    
   