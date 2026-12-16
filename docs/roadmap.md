# Roadmap - ThemeManager

Registro da evolução do projeto e das funcionalidades desenvolvidas ao longo de sua construção.

---

# Versão 1.0 — Primeira versão funcional

## Objetivo

Criar a primeira versão funcional do gerenciador de temas.

## Concluído

- Criar painel de interação no terminal.
- Exibir lista de temas disponíveis.
- Permitir escolha do usuário.
- Validar escolha do usuário.
- Implementar sistema de variações de temas.
- Armazenar tema e variação escolhidos em arquivo JSON.

---

# Integração com o Visual Studio Code

## Objetivo

Permitir que o programa altere automaticamente as configurações do VS Code.

## Concluído

- Ler o arquivo `settings.json` do VS Code.
- Localizar a chave `workbench.colorTheme`.
- Aplicar o tema escolhido automaticamente.
- Salvar alterações no arquivo de configuração.
- Criar arquivo interno para registrar o último tema e a última variação selecionados.

---

# Organização e qualidade do código

## Objetivo

Melhorar a estrutura interna do projeto e facilitar sua manutenção.

## Concluído

- Organizar a arquitetura do projeto.
- Separar responsabilidades entre módulos.
- Padronizar nomes de arquivos e variáveis.
- Melhorar a organização dos dados.
- Atualizar a documentação do projeto.

---

# Indexador automático de temas

## Objetivo

Detectar automaticamente os temas instalados no VS Code.

## Concluído

- Utilizar `pathlib` para acessar diretórios.
- Localizar extensões instaladas no VS Code.
- Ler arquivos `package.json` das extensões.
- Identificar extensões que possuem temas.
- Extrair informações dos temas disponíveis.
- Organizar as variações de cada tema.
- Gerar automaticamente a lista de temas disponíveis para seleção