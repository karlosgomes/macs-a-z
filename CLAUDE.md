# MACS A...Z

Livro de apresentações de MACS (10.º ano, currículo português), feito como o Matemática A...Z: uma só apresentação Reveal.js que abre com o índice e se divide em capítulos. Texto sempre em português europeu.

## Estrutura
- `index.html` + `libs/`: **gerados, não editar aqui**. Saem de `fontes/` com `fontes/_ferramentas/publicar_site.sh`.
- `fontes/`: fontes Quarto e Python. Tudo está explicado em `fontes/README.md`:
  - índice (1.º diapositivo) e capítulos (`index.qmd`);
  - geradores das tabelas de síntese (`_fonte_*`);
  - tema (`estilo.scss`);
  - barra do weblog (`_ferramentas/site/`).
- `img/logo.png`: logótipo.

## Organização (2026-11-15)
- **Navegação:** índice (1.º diapositivo) → Capítulo 1 «Divisão Justa» → para cada método (1.1 Licitações secretas, 1.2 Ajuste na Partilha, 1.3 Marcadores), um **Resumo** (abertura e ↓ diapositivos) e os **Problemas** (lista e ↓ problemas) → Síntese.
  - → passa de secção em secção e ↓ desce dentro de cada secção (`navigation-mode: vertical`).
  - Links de regresso «↩ índice» e «↩ problemas», postos por JavaScript em `navegacao.html`.
- **Ids:** `#/indice`, `#/lic`, `#/lic-problemas`, `#/lic-p1`…, `#/aw…`, `#/mk…`, `#/sintese`.
- **Formato:** 1600×900. A faixa escura do título fica fora do `.reveal` e só aparece no índice (classe `na-capa`), como no Matemática A...Z. Sem rodapé nem número do diapositivo; botões do canto inferior esquerdo e ícones da barra iguais aos do Matemática A...Z.
- **Letra igual à do Matemática A...Z** (2026-12-25, pedido do utilizador, pela mais pequena): índice — «Índice» 39px, capítulo 30px, links 24px; aberturas — rótulo 32,3px, nome 78px (`estilo.scss`). Se mudar num livro, mudar no outro.
- **Multiplex:** não é usado, por decisão do utilizador. As apresentações são para projetar.
- **Tabela de síntese sempre à esquerda**, com as linhas do passo em curso destacadas, e cálculos à direita, em todos os métodos.
- **Licitações secretas (desde 2026-11-16):** ponto de vista do jogador, como no Tannenbaum: alocação provisória = parte justa − valor dos bens recebidos; valores sempre com sinal, [+]{.pos} verde = recebe, [−]{.neg} vermelho = paga; o excedente calcula-se do ponto de vista do **fundo** (os sinais trocam: quem tem − entra com +, quem tem + entra com −; ex.: «Fundo: 100 + 70 − 80 = 90»); a parte do excedente soma-se (+30) e a alocação final é provisória + excedente. Nos textos finais junta-se «(paga)»/«(recebe)». Nas contas ao lado das tabelas, o resultado colorido vai dentro do LaTeX: `\textcolor{#16A34A}{\mathbf{+80}}` / `\textcolor{#DC2626}{\mathbf{-100}}` (o MathJax não aceita `\textcolor[HTML]{…}`); nas tabelas, texto com `.pos`/`.neg`. A app Divisão Justa faz o mesmo. (O exame só pede «paga/recebe»; os critérios do IAVE não usam sinais.)
- **Caixa do fundo:** os cálculos do fundo comum vão numa `::: {.cofre}` (estilo em `estilo.scss`: título «Fundo comum (cofre)» numa etiqueta vermelha ao centro do rebordo azul, como uma tcolorbox), com a conta partida em duas linhas se for comprida.
- **Ajuste na Partilha:** $x$ é a fração que **passa** para o outro jogador.
- **Marcadores, exemplo do resumo (2026-12-03, pedido do utilizador):** o frasco de 20 doces da apresentação dele `Metodo_Marcadores_0.pdf` (Alice, Bianca, Carla, Diana; marcas A 5,11,16 · B 4,8,15 · C 6,9,14 · D 5,10,16; empate $A_3$/$D_3$ por sorteio → Alice; excedente 5, 6, 10, 11), **sem valores em euros**. Imagens recortadas dessa apresentação (são do Tannenbaum; o utilizador escolheu usá-las, avisado dos direitos) em `img/doces/d01…d20.png` + `frasco.jpg`; filas com `linha(..., fotos=True)` (classe `.linha.fotos`). O antigo exemplo do Teodoro/Vanessa/Rudy (com €) passou a **Problema 6** (com o «Experimenta!»).
- **Tabela e cálculo à direita em sincronia (2026-11-22):** uma linha da tabela que mostra uma decisão (o item a dividir, a ordem, «Passar … todo?», a partilha final) só aparece com o fragmento da direita que faz esse cálculo. No modelo: `{{A:caso:estados:3,4@1;6@2}}` (as linhas desses estados são fragmentos com esse `data-fragment-index`) e, à direita, `::: {.fragment fragment-index=1}`. As linhas-fragmento têm `data-id` único, senão o auto-animate mostrava-as logo. As linhas ainda por fazer (cinzentas) não revelam o item: rótulos «Passar … todo?» e «Divide-se …», e o «(empate)» só a partir da 1.ª fase (`rotf` em `tabela_aw.py`; a app Divisão Justa faz o mesmo).
- **Capítulo 2 · Divisão Justa (caso contínuo)** (desde 2026-12-06; o Capítulo 1 passou a chamar-se «Divisão Justa (caso discreto)»): 2.0 O valor de um pedaço (`#val…`), 2.1 Divisor-Selecionador (`#ds…`) 2.2 Divisor Único (`#du…`) 2.3 Selecionador Único (`#su…`) e 2.4 Último a Diminuir (`#ud…`, versão dos exames) e a síntese (`#sintese-c`, `fontes/_sintese_continuo.qmd`) feitos. Fontes em `fontes/_fonte_continuo/` (figuras SVG geradas por `figuras.py`); pormenores e lista dos itens de exame no `fontes/README.md`. No índice, os capítulos ficam lado a lado (CSS `:has(.topico + .topico)`; com três, desde 2026-12-25, três colunas com letra de 24 px — pedido do utilizador: em coluna não cabia).
- **Capítulo 3 · Modelos Matemáticos em Finanças** (desde 2026-12-25, pedido do utilizador; segue as Aprendizagens Essenciais, `~/MACS_26_27/macs_10_-_vf.pdf`, pp. 30–33, e a planificação de 2026/27, 2.º período). Vai «por pequenos passos» (pedido do utilizador). Feito: **3.1 Comparar propostas e tarifários** (`#tar…`, `fontes/_corpo_09_tarifarios.qmd`, **escrito à mão**, sem gerador): resumo (escolher a proposta, fixo + por unidade com os ginásios A/B, escalões com a água 5/10/acima de 15 m³, percentagens, linear ou exponencial, Python do IVA das AE, em resumo) e 6 itens de exame (1 CineJov 2017 Ép. esp., 2 parque de diversões 2017 1.ª F, 3 aluguer de automóveis 2018 Ép. esp., 4 bicicletas BEA 2020 Ép. esp., 5 peça de teatro 2018 2.ª F, 6 rádio OnOfff 2021 Ép. esp.), cada um com Enunciado, Resolução e **Explora** (Observable: cursores ou caixas e gráfico do Observable Plot com as propostas; nomes das células com prefixo `tr`, `t1`…`t6`, porque o runtime é um só; números com `fmtPT`). Materiais do utilizador: fichas em `/media/carlos/370A2B54099B0110/MACS/2023_24/Modelos Financeiros/` (Fichas Formativas 1–7) e `2024_25/10CLH1/Modelos_Financeiros/` (Fichas de Trabalho 1–4 e a compilação de exames `modelos_financeiros.pdf` + `_resol`, 34 itens de 2007 a 2024). Por fazer: impostos (IVA, combustíveis, ISV, IMI), inflação, salários e IRS (verificar antes os valores de 2026), juros e crédito.
- **Capítulo novo** (por exemplo, partilha no caso contínuo, eleições, finanças):
  - um corpo `_corpo_…qmd` com `# … {#id .capitulo data-rotulo="2.1 · Resumo"}` e `# … · Problemas {#id-problemas .lista-problemas}`;
  - um bloco no índice de `index.qmd`;
  - o `{{< include >}}`.

## Publicação
- **Repositório:** https://github.com/karlosgomes/macs-a-z (ramo `main`), com GitHub Pages a partir da raiz. Endereço: https://karlosgomes.github.io/macs-a-z/ (links por diapositivo: `#/lic-p3`).
- **Publicar** = `publicar_site.sh` + `git commit` + `git push`. Se o `estilo.scss` mudou, o tema gerado muda de nome (`libs/revealjs/dist/theme/quarto-<hash>.css`): fazer `git add -A libs`, senão o site fica sem tema. **Perguntar ao utilizador antes do push.**
- **Menu:** o item «MACS A...Z» está nos menus do weblog, do Matemática A...Z e das Apps de Matemática. Se o menu do weblog mudar, atualizar à mão `fontes/_ferramentas/site/barra.html`.
