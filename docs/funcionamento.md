# Funcionamento

O usuário inicia o programa através do arquivo `main.py`, responsável por controlar o fluxo principal da aplicação.

## Funcionamento do código — versão atual

O fluxo de execução do programa ocorre da seguinte forma:

1. O usuário inicia a aplicação através do `main.py`.
2. O programa executa o indexador de temas.
3. O indexador localiza a pasta de extensões instaladas do VS Code.
4. O sistema percorre os arquivos `package.json` das extensões.
5. O programa identifica quais extensões possuem temas disponíveis.
6. As informações dos temas são extraídas, incluindo `label`, `uiTheme` e `path`.
7. As variações são agrupadas de acordo com suas respectivas extensões.
8. O menu de temas é exibido com as extensões que possuem temas.
9. O usuário seleciona uma extensão.
10. O sistema valida a escolha e retorna os dados da extensão selecionada.
11. O menu de variações exibe somente as variações pertencentes à extensão escolhida.
12. O usuário seleciona uma variação.
13. O sistema valida a escolha e retorna os dados da variação selecionada.
14. O programa atualiza a chave `workbench.colorTheme` no arquivo `settings.json` do VS Code.
15. As escolhas do usuário são armazenadas no arquivo `estado_atual.json`.

## Responsabilidades do `main.py`

O arquivo `main.py` é responsável por:

- Iniciar a aplicação.
- Executar o indexador de temas.
- Controlar o fluxo principal do programa.
- Encaminhar os dados entre os módulos.
- Solicitar as escolhas do usuário através dos menus.
- Chamar os módulos responsáveis pela aplicação e pelo salvamento das configurações.

## Responsabilidades do indexador

O módulo `dados/indexador.py` é responsável por:

- Localizar as extensões instaladas no VS Code.
- Ler os arquivos `package.json`.
- Identificar extensões que disponibilizam temas.
- Extrair as informações dos temas.
- Agrupar as variações por extensão.
- Retornar os dados organizados para o restante da aplicação.

## Fluxo resumido

```text
main.py
   ↓
Execução do indexador
   ↓
Localização das extensões do VS Code
   ↓
Leitura dos package.json
   ↓
Identificação e agrupamento dos temas
   ↓
Exibição do menu de temas
   ↓
Escolha e validação
   ↓
Exibição das variações disponíveis
   ↓
Escolha e validação
   ↓
Aplicação do tema no VS Code
   ↓
Atualização do estado_atual.json
```

## Armazenamento de dados

O ThemeManager utiliza dois arquivos JSON com responsabilidades distintas:

- `estado_atual.json` → armazena o tema e a variação escolhidos pelo usuário.
- `settings.json` (Visual Studio Code) → armazena as configurações do editor, incluindo o tema ativo.

As informações sobre os temas disponíveis não precisam mais ser mantidas manualmente em arquivos JSON, pois são identificadas automaticamente durante a inicialização do programa.