# MACS A...Z: fontes do livro de apresentações

O MACS A...Z é uma só apresentação Reveal.js, feita com Quarto (1.9), organizada como o Matemática A...Z. Abre logo com o índice (com a faixa escura do título, como no Matemática A...Z), e cada capítulo divide-se em subcapítulos.

```
índice → Capítulo 1 · Divisão Justa (caso discreto)
                  1.1 Licitações secretas · Resumo (↓ diapositivos) → Problemas (↓ lista e problemas)
                  1.2 Ajuste na Partilha  · Resumo → Problemas
                  1.3 Marcadores          · Resumo → Problemas
                  Síntese: os três métodos
       → Capítulo 2 · Divisão Justa (caso contínuo)
                  2.0 O valor de um pedaço · Resumo → Problemas
                  2.1 Divisor-Selecionador · Resumo → Problemas
                  2.2 Divisor Único        · Resumo → Problemas
                  2.3 Selecionador Único   · Resumo → Problemas
                  2.4 Último a Diminuir    · Resumo → Problemas
                  Síntese: os quatro métodos (#sintese-c)
       → Capítulo 3 · Modelos Matemáticos em Finanças
                  3.1 Percentagens e o percurso do IVA · Resumo → Problemas (#iva)
                  3.2 Juros simples e compostos · Resumo → Problemas (#jur)
                  3.3 Comparar propostas e tarifários · Resumo → Problemas (#tar)
```

- **Navegação:** **→** passa de secção em secção e **↓** desce dentro de cada secção (`navigation-mode: vertical`). Cada diapositivo tem um link de regresso: «↩ índice» nos resumos e nas aberturas, «↩ problemas» nos problemas.
- **Formato:** 1600×900.
- **Links diretos:** `#/indice`, `#/lic`, `#/lic-problemas`, `#/lic-p3`, … (no endereço). Nos `.qmd`, os links internos escrevem-se `[Resumo](#lic)`, sem a barra: o Quarto acrescenta-a (com `#/lic` ficava `#//lic` e ia parar ao 1.º diapositivo)
- **Multiplex:** não é usado. As apresentações são para projetar.

## Ficheiros
| Ficheiro | O que é |
|---|---|
| `index.qmd` | Índice (1.º diapositivo, com a ajuda das teclas), abertura do capítulo; inclui os corpos dos subcapítulos e a síntese |
| `_corpo_01_licitacoes.qmd`, `_corpo_02_ajuste.qmd`, `_corpo_03_marcadores.qmd` | **Gerados, não editar.** Resumo e problemas de cada método |
| `_fonte_licitacoes/_01_licitacoes_secretas_modelo.qmd` + `tabela.py` | Modelo e gerador das licitações (`{{T:caso:estados}}`) |
| `_fonte_ajuste/_02_ajuste_na_partilha_modelo.qmd` + `tabela_aw.py` | Modelo e gerador do Ajuste na Partilha (`{{A:caso:estados}}`) |
| `_fonte_marcadores/_03_marcadores_modelo.qmd` + `linhas.py` | Modelo e gerador dos marcadores (`{{L:linha}}`, `{{S:caso:estados}}`) |
| `_fonte_licitacoes/problemas_anteriores.qmd` | Problemas que saíram das licitações quando entraram os itens de exame |
| `_fonte_continuo/_04_valor_modelo.qmd`, `_05_divisor_selecionador_modelo.qmd`, `_06_divisor_unico_modelo.qmd`, `_07_selecionador_unico_modelo.qmd`, `_08_ultimo_a_diminuir_modelo.qmd` + `figuras.py` | Capítulo 2 (caso contínuo): `figuras.py` desenha as figuras em SVG (bolos em setores com `bolo()`, sandwiches, terrenos e parques em faixas com `barra()`), troca cada linha `{{F:nome}}` do modelo pela figura e escreve os `_corpo_04_…`, `_corpo_05_…`, `_corpo_06_…qmd` (**gerados, não editar**). Também desenha o terreno (`terreno()`) e verifica as declarações e distribuições do Divisor Único (`declara`, `distribuicoes`). As contas dos problemas estão lá, em frações, com `assert` |
| `_corpo_09_tarifarios.qmd` | Capítulo 3, 3.3 Comparar propostas e tarifários: **escrito à mão** (sem gerador; lista com `.problemas-az`, letra dos problemas do Matemática A...Z), com células Observable (Explora) |
| `_corpo_10_iva.qmd` | Capítulo 3, 3.1 Percentagens e o percurso do IVA: **escrito à mão** (sem gerador), resumo (percentagens, Python do IVA, mesa de madeira da serração ao consumidor, valor acrescentado, Explora) e 3 problemas de exame (eletricidade 2024, compras online 2019, automóvel do Ivo 2015). |
| `_corpo_11_juros.qmd` | Capítulo 3, 3.2 Juros simples e compostos: **escrito à mão** (sem gerador), resumo segundo as AE e 4 problemas de exame (Carla 2013, Jerónimo 2011, Mariana 2018, António 2010). |
| `_sintese.qmd` | Quadro final: os três métodos do caso discreto |
| `_sintese_continuo.qmd` | Quadro final do Capítulo 2 (os quatro métodos) e «Como reconhecer o método num enunciado» (escrito à mão, sem gerador) |
| `_quarto.yml`, `estilo.scss` | Configuração e tema (estilo «clean» do Matemática A...Z) |
| `_ferramentas/site/` | Barra do weblog, com os mesmos ícones do Matemática A...Z, e faixa do título (`barra.html`, `cabecalho.html`); `navegacao.html`: links de regresso, faixa só no índice (com o conteúdo a começar abaixo dela) e os botões do canto inferior esquerdo, iguais aos do Matemática A...Z (índice, todos os diapositivos, caneta, quadro, apagar, ecrã inteiro; feitos à mão com o CSS do plugin customcontrols e Font Awesome 6) |
| `_ferramentas/publicar_site.sh` | Gera tudo e põe `index.html` + `libs/` na raiz de `~/site/macs-a-z` |
| `_ferramentas/links_python.py` | Põe, por baixo de cada código Python, o botão «▶ Abrir e correr na app Python» (link `#codigo=…&nome=…` para a app *Python no navegador*) |
| `_ferramentas/capturas.py` | Capturas de ecrã dos diapositivos (`RAIZ=~/site/macs-a-z python3 _ferramentas/capturas.py index.html pref 1 2 3`) |

## Regras de cada subcapítulo
- **Cabeçalho do subcapítulo:** `# Título {#lic .capitulo data-rotulo="1.1 · Resumo"}`, com os diapositivos do resumo por baixo, em `##`.
- **Problemas:**
  - `# Licitações secretas — Problemas {#lic-problemas .lista-problemas}`, como no Matemática A...Z: HTML com `div.indice.largo`, o link «Ver o resumo teórico» (`#/lic`) e `ol.duas-colunas` com «Título — pormenor» a ligar a `#/lic-p1` …; o título fica em cima (o `navegacao.html` tira a classe `center` que o Quarto põe nos diapositivos de nível 1). Depois vêm os problemas;
  - cada enunciado tem o id: `## Problema 1 · … {#lic-p1 auto-animate=true}`.
- **Tabela de síntese sempre presente**, em todos os métodos: tabela à esquerda, com as linhas do passo em curso destacadas, e explicações e cálculos à direita.
- **Ajuste na Partilha:** $x$ é sempre a fração do bem dividido que **passa** para o outro jogador, $V - vx = P + px$. Nunca usar $1-x$.
- **Números:** todos os cálculos dos geradores são feitos em frações exatas, com verificações (`assert`) contra os resultados conhecidos.

## Compilar e publicar
```bash
cd ~/site/macs-a-z/fontes
./_ferramentas/publicar_site.sh     # gera os corpos e os links, compila e copia index.html e libs/ para ~/site/macs-a-z
quarto preview index.qmd            # pré-visualizar enquanto se edita (os ficheiros locais estão no .gitignore)
```
Para publicar: `git commit` e `git push` em `~/site/macs-a-z`. Perguntar antes ao utilizador.

- **Teclas:** C escreve por cima, B abre o quadro branco, Del apaga, F põe em ecrã inteiro, Esc mostra todos os diapositivos. Sem rodapé, sem número do diapositivo e sem o menu do Quarto (`menu: false`, `chalkboard: buttons: false`): os botões do canto inferior esquerdo fazem tudo. Nos `.qmd`, ícones Font Awesome em `<span class="fa-solid …">` (o Quarto troca `<i></i>` vazios por `<em>`).
- **«Experimenta!»:** usa Observable e funciona no site (por HTTP). Com o ficheiro aberto por duplo clique, fica em branco.

## Itens de exame
`~/MACS_26_27/Partilha/divisao_justa.pdf` (compilação de mat.absolutamente.net; fica fora do site) tem 26 itens de exame sobre partilha.

| Método | Itens |
|---|---|
| **Licitações secretas** | 2026 Ép. esp. · 2025 2.ª F · 2022 1.ª F · 2021 Ép. esp. · 2021 1.ª F · 2019 2.ª F (aluguer) · 2018 Ép. esp. · 2017 2.ª F · 2015 1.ª F · 2013 2.ª F (com Hondt) · 2011 2.ª F (40/30/30) · 2010 1.ª F · 2008 1.ª F |
| **Ajuste na Partilha** | 2025 Ép. esp. · 2023 1.ª F · 2021 1.ª F · 2020 1.ª F · 2018 1.ª F · 2016 Ép. esp. · 2015 Ép. esp. · 2015 2.ª F |
| **Marcadores** | 2026 2.ª F · 2024 Ép. esp. · 2019 1.ª F |

Os problemas das licitações são itens de exame. Os do Ajuste vêm das fichas e testes da ESA e de livros (Tannenbaum; Brams e Taylor). Nos Marcadores, os Problemas 1–6 vêm das fichas, testes e livros; desde 2026-12-04 há também os três itens de exame (7 = 2019 1.ª F, 8 = 2024 Ép. esp., 9 = 2026 2.ª F; no 9, X e Y são marcas de dono desconhecido, classe `.mk.px`, resolvido nos dois casos) e os exercícios 58–60 do cap. 3 de Tannenbaum, *Excursions in Modern Mathematics* (10–12; marcas calculadas por `marcas_exatas` em `linhas.py`, com `assert`).

## Erros encontrados nas fontes antigas
- **Teste de 06/12/2018 (V2.5), q. 5 (Ajuste na Partilha):** as opções usam 53 em vez de 55, por isso nenhuma está correta.
- **`Aplicaçaometodospartilha.pdf`:** ajusta pelo gato em vez de pelo apartamento, escreve «Pedro» em vez de «Gonçalo» e diz que as licitações são «livres de inveja».
- **`Teoria das Partilhas.pdf`, p. 14:** escreve «145 000 − 120 000 = 265 000», com o sinal trocado.

## Caso contínuo (Capítulo 2, desde 2026-12-06)
- **Nomes dos métodos** (os do professor): Divisor-Selecionador, Divisor Único, Selecionador Único, Último a Diminuir. O 2.0 «O valor de um pedaço» (sistema de valores, valor de um setor ou faixa por proporcionalidade, parte justa ≥ 1/N) vem antes dos métodos, porque é o que mais sai em exame.
- **Fontes:** ficha «Partilha Equilibrada (caso contínuo)» de 2021/22 (48 problemas) e apresentação da aula observada (Divisor único), em `/media/carlos/370A2B54099B0110/MACS/Divisao_Justa/Materiais/2021_2022/`; itens de exame em `~/MACS_26_27/Partilha/divisao_caso_continuo.pdf` (+ `_resol`), compilação do mat.absolutamente.net de 27/11/2026.
- **Itens de exame do caso contínuo** (todos os que há até 2026): valor de um pedaço — 2023 2.ª F (pizza do José, está no 2.1), 2021 2.ª F (anfiteatro), 2020 Ép. esp. (parque), 2019 Ép. esp. (centro comercial), 2018 2.ª F (ilha); Último a Diminuir — 2025 1.ª F (piza dos primos), 2022 2.ª F (parque de campismo), 2020 2.ª F (Interrail), 2016 1.ª F (MaréFest). Em 2024 e 2026 não saiu caso contínuo.
- **Exemplo dos resumos 2.0 e 2.1:** o bolo do Jacinto (24 €, chocolate 18 €, baunilha 6 € para ele; corte justo $P_1$ = 120° de chocolate); o Jerónimo gosta por igual dos dois sabores (acrescentado para o exemplo: escolhe $P_2$, 16 €).
- **2.2 Divisor Único (2026-12-06):** exemplo da aula observada (Ana divisora; Berta {P2, P3}, Carla {P1}: duas distribuições; impasse Berta {P1}, Carla {P1}: Ana fica com P2, P1 + P3 por Divisor-Selecionador; prova ½ × ⅔ = ⅓). «Declarações (ou licitações)». Problemas 1–10 = exercícios 12, 15, 14 (sem a d.2), 16, 17, 18, 19, 25, 26 e 27 da ficha. Nos enunciados com lista de selecionadores seguida de alíneas, as alíneas vão como texto (`[a)]{style=…}`), senão o Pandoc junta-as à lista.
- **2.3 Selecionador Único (2026-12-06):** três jogadores (Fink, 1964): D₁ e D₂ dividem por Divisor-Selecionador, cada um subdivide em 3, o selecionador escolhe um pedaço de cada. Exemplo do resumo = ex. 30 da ficha (Ângela 9/27, Boris 12/18, Carlos 24/12 €, baunilha/framboesa; Boris corta na vertical, Ângela escolhe P1; subdivisões escolhidas por mim: A1 = 90° baunilha + 10° framboesa, A2 = A3 = 40° framboesa; B1 = 75° baunilha, B2 = 15° baunilha + 40° framboesa, B3 = 50° framboesa; Carlos fica com A1 e B1, 22,67 €). Problemas = ex. 29, 32, 33, 34 e 37 (as subdivisões não são únicas: é «uma resposta possível»). Contas com `val()` em `figuras.py`.
- **2.4 Último a Diminuir (2026-12-06):** Banach e Knaster. Segue a **versão dos exames**: a volta seguinte começa no jogador **a seguir** ao que recebeu; se ninguém retificar, fica quem começou; com dois, Divisor-Selecionador. Um diapositivo avisa que no Tannenbaum (e na ficha) cada volta começa no primeiro jogador da ordem. Exemplo do resumo inventado (Ana, Bruno, Carla, Diogo, Eva). Problemas: ex. 41 e 42 da ficha (escolhidos porque aí as duas versões dão a mesma resposta), ex. 47 (sandwich, Lori reclama [0, 8/3]) e os quatro exames (2016, 2020, 2022, 2025), verificados com `ultimo_a_diminuir()` em `figuras.py`. Ficaram de fora os ex. 39, 40, 43, 44 (a resposta depende da versão) e 45, 46, 48.
- **«Experimenta!» (2026-12-07):** último diapositivo do resumo de cada método do Capítulo 2, com o link para a app Divisão Justa no modo contínuo certo (`#m=cval&ex=0`, `#m=cds&ex=0`, `#m=cdu&ex=1`, `#m=csu&ex=0`, `#m=cud&ex=0`).
