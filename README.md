# Piauí: Crônicas do Tempo

Plataforma gamificada para o ensino de **história do Piauí**, com foco inicial em
alunos do Ensino Fundamental. O jogador percorre cinco cidades do estado, coleta
informações ao longo das fases e usa o que aprendeu para responder a um quiz.

Projeto de extensão desenvolvido pela **Equipe GameDev** em GDevelop 5.

![GDevelop](https://img.shields.io/badge/GDevelop_5-000000?style=flat-square&logo=gdevelop&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

---

## Sobre

O objetivo é ensinar história do Piauí por meio de jogo, não de texto. A ideia da
gamificação é aplicar mecânicas e dinâmicas de jogo fora do contexto de
entretenimento, para motivar e ensinar de forma lúdica.

O jogador atravessa fases de plataforma e minigames que o levam a reunir
informações sobre cada cidade. Essas informações voltam no quiz, de modo que o
conteúdo histórico é exercitado em vez de apenas apresentado — trabalhando
lógica, agilidade e memória.

---

## O jogo

Cinco cidades, cada uma com fase de plataforma e tela de preparação própria:

| Cidade | O que aparece |
| --- | --- |
| **Teresina** | Fase de plataforma e minigame de point-and-click |
| **Oeiras** | Fase de plataforma — catedral, Casa das 12 Janelas, teatro |
| **Parnaíba** | Fase de plataforma — Porto das Barcas, praia de Luís Correia |
| **Campo Maior** | Fase de plataforma |
| **São Raimundo Nonato** | Fase de plataforma — Pedra Furada, Serra da Capivara |

Além das fases:

- **Mapa de seleção** do estado, em pixel art, que marca as cidades já concluídas
- **Minigame de escavação** — arqueologia, no contexto da Serra da Capivara
- **Minigame de navegação** — fase aquática
- **Minigame point-and-click** em Teresina
- **Quiz** com sorteio de perguntas e validação de respostas

A progressão é por conclusão: cada cidade tem sua variável global
(`teresina_concluida`, `oeiras_concluida`, `parnaiba_concluida`,
`camporMaior_concluida`, `srn_concluida`), e as fases de plataforma têm
checkpoints.

---

## Estrutura do repositório

O projeto usa o **formato dividido** do GDevelop: cada cena e cada folha de
eventos externos fica em arquivo próprio, o que torna o histórico legível e
reduz conflito de merge.

```
ProjetoGameDEv4.json          # projeto GDevelop (índice, recursos, objetos)
layouts/                      # 20 cenas, uma por arquivo
externalEvents/               # 5 folhas de eventos reutilizáveis
eventsFunctionsExtensions/    # 10 extensões
assets/                       # 331 recursos declarados (imagens, áudio, fontes)
referencias/                  # arte-fonte e fotografia, fora do build
docs/                         # diagnóstico técnico e custo de pixel art
tools/                        # validador e ferramentas de manutenção
.github/workflows/validar.yml # CI
```

### Eventos externos

`plataforma_animacao_player`, `plataforma_camera_e_cenario` e
`plataforma_controles_e_transicoes` concentram a lógica comum às cinco fases, em
vez de repeti-la em cada cena. `gerar_pergunta` e `validar_resposta` fazem o
mesmo pelo quiz.

### Extensões

`advancedjump` · `arraytools` · `autotyping` · `behaviorremapper` ·
`dynamicwater` · `ellipsemovement` · `panelspritebutton` ·
`platformercharacteranimator` · `smoothcamera` · `spritetoggleswitch`

### `referencias/`

Fotografia e arte-fonte que o jogo **não** carrega. Fica fora do sistema de
recursos do GDevelop de propósito: nada ali entra no build nem pesa no download
do aluno. É o material a partir do qual os fundos são redesenhados na grade de
pixel art definida em [`docs/01-DIAGNOSTICO.md`](docs/01-DIAGNOSTICO.md).

---

## Como abrir

1. Instale o [GDevelop 5](https://gdevelop.io/).
2. Clone o repositório.
3. No GDevelop: **Abrir um projeto** → selecione `ProjetoGameDEv4.json`.

O projeto abre com todas as cenas e recursos no lugar — a CI garante isso a cada
push.

---

## Validação

O repositório tem um portão de integridade próprio, que a CI roda em todo push e
pull request:

```bash
python3 tools/validar_projeto.py            # erros reprovam, avisos passam
python3 tools/validar_projeto.py --estrito  # avisos também reprovam
```

**Reprova o build:**

| Verificação | Por quê |
| --- | --- |
| Recurso declarado cujo arquivo não existe | O projeto não abre igual em outra máquina |
| Referência a recurso não declarado | Objeto, cena ou evento aponta para o nada |
| Caminho absoluto de máquina de autor | Vaza caminho pessoal e quebra fora daquela máquina |
| Separador do Windows no campo `file` | Quebra em Linux e macOS |

**Passa, mas conta a sujeira:** recursos declarados sem uso, arquivos em disco
sem recurso declarado, e arquivos idênticos byte a byte. Não quebram o jogo;
pesam no repositório e no download do jogador.

O validador tem seus próprios testes:

```bash
python3 tools/teste_validar_projeto.py
```

Outras ferramentas em [`tools/`](tools/): `normalizar_assets.py`,
`conferir_build.py`, `comparar_build.py` e `tirar_print.mjs`.

---

## Tecnologias

| Camada | Ferramenta |
| --- | --- |
| Motor | GDevelop 5 — lógica visual baseada em eventos, estendida com JavaScript |
| Arte | LibreSprite, Photoshop, PhotoDirector |
| Manutenção | Python 3 (validador e ferramentas), Playwright (captura de tela) |
| CI | GitHub Actions |

O GDevelop monta a lógica por eventos visuais, sem exigir programação direta. A
incorporação de JavaScript entra onde o evento visual não alcança: comportamento
próprio, manipulação direta de objetos e controle de estado.

---

## Equipe GameDev

**Orientadores:** Prof. Henrique Miller · Prof. Ramon Vaz

**Alunos:** Abraão · Beatriz · Daniel · Eduardo · Francinara · Guilherme ·
Mateus · Moisés · Raimundo

O trabalho foi dividido em três times:

| Time | Responsabilidade |
| --- | --- |
| **Negócio** | Pesquisa histórica, definição de cenário, perguntas do quiz |
| **Design** | Arte, cenários e identidade visual |
| **Dev** | Jogo de plataforma, minigames e quiz |

**Processo:** estudo de viabilidade → definição de escopo → organização das
atividades → desenvolvimento e teste. Metodologias de mapa mental, Scrum e
Kanban, com reuniões semanais e trabalho assíncrono.

---

## Aviso

Projeto acadêmico de extensão, em desenvolvimento. O conteúdo histórico é
material didático produzido pela equipe para fins educacionais.
