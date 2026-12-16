
def escolha_tema(menu_temas):
    titulo = "THEMES MANAGER"
    print(f'{titulo:-^40}')

    for i, tema in enumerate(menu_temas, start=1):
        print(f'[{i}] - {tema.get("name")}')

    while True:
        try:
            opcao_usuario = int(input('\nQual é a opção desejada? '))
            print('-' * 40)

            if 1 <= opcao_usuario <= len(menu_temas):
                tema_escolhido = list(menu_temas)[opcao_usuario - 1]
                
                return tema_escolhido

            print('Opção inválida!')

        except ValueError:
            print('Digite apenas números.')
            

