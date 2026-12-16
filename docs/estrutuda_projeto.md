# Estrutura do Projeto

## main.py

Arquivo principal responsável por iniciar a aplicação e controlar o fluxo de execução.

Responsabilidades:

- Executar o indexador de temas.
- Encaminhar os dados para os menus de seleção.
- Controlar o fluxo entre a escolha do tema e sua variação.
- Aplicar o tema escolhido no VS Code.
- Salvar as escolhas do usuário.

---

## dados/

Contém os módulos responsáveis pela identificação e organização dos temas disponíveis no VS Code.

Arquivos:

- `indexador.py` → localiza as extensões instaladas no VS Code, lê seus arquivos `package.json` e identifica os temas disponíveis.

Responsabilidades:

- Localizar a pasta de extensões do VS Code.
- Identificar extensões que disponibilizam temas.
- Extrair informações dos temas, como `label`, `uiTheme` e `path`.
- Agrupar as variações de acordo com suas respectivas extensões.
- Retornar os dados organizados para utilização pela aplicação.

---

## docs/

Contém a documentação do projeto.

Arquivos:

- `funcionamento.md`
- `roadmap.md`
- `ideias.md`
- `decisoes.md`

---

## interface/

Responsável pelo gerenciamento da interação com o usuário.

Contém as funções responsáveis por:

- Exibir o menu de temas disponíveis.
- Exibir as variações pertencentes ao tema selecionado.
- Receber