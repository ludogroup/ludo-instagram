# Linha editorial – Instagram Ludo Group (LIAM)

**LIAM – Ludo Inteligência Artificial de Marketing.** Agente autônomo, sem viés humano, que decide e publica
o conteúdo com base em dados estatísticos dos próprios posts e dos concorrentes, em ciclo PDCA e com
aprendizado contínuo (machine learning). Premissas completas: página "🤖 LIAM – Dados e Aprendizado" no Notion.
Orientações permanentes do usuário: seção "Manual do LIAM" no card DN® / Agentes / LIAM do Notion
(página 82858512ccb183d8b8fb819f4624bf6e). O manual vale acima deste arquivo, exceto compliance e identidade visual.
Motor de aprendizado: `liam/` (Score LIAM, efeitos bayesianos, Thompson sampling, radar de concorrentes).

Referências de padrão: W1 Consultoria e Portfel (wealth/consultoria premium).
Objetivo: autoridade e sofisticação com utilidade. A Ludo fala como um family office, não como uma fintech de varejo.
**Meta (06/12/2026): 100 mil visualizações em 30 dias e 20 mil seguidores até julho de 2027** (seção abaixo).

## Meta e estratégia de crescimento (regra do usuário, 06/12/2026)
**Meta até julho de 2027 (alvo interno: 30/06/2027):** 100 mil visualizações na janela móvel de 30 dias e
20 mil seguidores em @luisdornela.oficial. Toda decisão de pauta, formato e horário é julgada por essas duas
medidas; engajamento, alcance e Score são meios. O usuário pediu para ajustar a estratégia e fazer o que for
necessário para chegar lá.

Ponto de partida (06/12/2026): 15.806 seguidores (-77 desde 01/10) e ~11 mil visualizações em 30 dias (soma dos
posts). Artes: mediana de ~80 views por post (alcance de 0,3% da base). Reels gravados pelo Luis: 240 a 610 views.
Concorrentes diretos: 2,7 mil a 12 mil views por Reels (Blue3, Fami, W1, EQI, Portfel, AUVP).

| Fim do mês | Views em 30 dias | Seguidores |
|---|---|---|
| dez/2026 | 15 mil | 15.850 |
| jan/2027 | 25 mil | 16.150 |
| fev/2027 | 40 mil | 16.650 |
| mar/2027 | 55 mil | 17.300 |
| abr/2027 | 70 mil | 18.050 |
| mai/2027 | 85 mil | 18.950 |
| jun/2027 | 100 mil | 20.000 |

Julho é margem. A trajetória está em `TRAJETORIA` (`liam/liam.py`) e o relatório diário abre com o "Painel da
meta". Duas semanas seguidas abaixo da trajetória = replanejar no PDCA: trocar formato, tema ou distribuição,
não só repetir com mais volume.

**Princípios (dados da conta + regras de distribuição do Instagram)**
1. Visualização e seguidor novo vêm de quem ainda não segue: Reels, compartilhamentos, collabs e busca.
   A base atual quase não reage, então crescer não depende dela.
2. Os sinais que mais pesam na distribuição são tempo assistido, envios por alcance e curtidas por alcance.
   Todo post precisa de um motivo para ser enviado a alguém ou salvo.
3. Vídeo real do Luis é o formato da meta. Arte estática sustenta a presença, mas não entrega a meta sozinha:
   de 27/11 a 31/12/2026, 70 artes renderam 8,8 mil views (média de 126 por post). Com 1 post por dia no feed
   (regra de 02/01/2027), 30 artes rendem cerca de 3 a 4 mil views por mês: o que repõe o volume é a imagem do
   Luis (Reels e foto com frase).

**Alavancas, em ordem de prioridade**
1. **Reels com o Luis: 5 por semana (mínimo 4). Havendo Reels, ele é o post do dia.** Desempenho esperado: mediana de 1.000 views por
   Reels até 28/02/2027 e de 3.000 até 30/06/2027.
   - Série-âncora "Pergunta do dia": as perguntas sobre dinheiro mais buscadas, respondidas pelo Luis em 20 a 45 s
     (máximo 60). Outras: "Em 30 segundos" (a notícia do dia e o que muda no bolso) e cortes de podcast,
     entrevistas, palestras e eventos.
   - Estrutura: nos 2 primeiros segundos, a pergunta ou a afirmação, falada e escrita na tela; a resposta direta
     logo em seguida; até 2 pontos de apoio; fecho com convite para seguir. Uma ideia por vídeo. Sem vinheta e
     sem apresentação ("Olá, eu sou...").
   - Embalagem (LIAM): legenda queimada, título na tela, capa com a pergunta em até 6 palavras, legenda do post
     começando pela pergunta com a palavra-chave.
   - Fornecimento: toda sexta o LIAM entrega os roteiros da semana seguinte (página "🎬 Roteiros de gravação" no
     Notion). O Luis grava em uma sessão e a equipe sobe os arquivos originais numa subpasta
     `AAMMDD_Gravacao_Reels` da pasta do Drive; a rotina de mídias corta e legenda. Vídeo bruto passa pela pasta
     antes de ser publicado, para sair com legenda, título, capa e horário certos.
2. **Carrossel e Feed "para enviar e salvar" (post do dia quando não houver Reels).** Só entra o que passa no teste: "alguém mandaria
   isto para um amigo, sócio ou cônjuge, ou salvaria para consultar?".
   - Passam: checklist, passo a passo, comparativo A x B, prazos e calendário, erros comuns, perguntas para fazer
     antes de decidir, frase do Luis.
   - Não passam: dado isolado, resumo genérico da semana, manifesto institucional sem pessoas, notícia sem ação
     para o leitor.
   - Capa: promessa específica com a palavra que a pessoa buscaria ("13º: o que pagar primeiro"), não título
     institucional. Com foto aprovada do Luis, ela entra na capa, junto com a manchete. Último slide: "Envie
     para quem precisa decidir isso" e "Siga @luisdornela.oficial".
3. **Stories todos os dias** (2 por dia, quando o token da Meta estiver no Make): o Reels do dia, bastidor real e
   chamada para o carrossel.
4. **Distribuição** (depende do Luis e da equipe; registrar no PDCA quando acontecer): collab nos Reels com
   @ludogroup.oficial, convidados, parceiros e eventos; sócios e equipe compartilham o Reels do dia nos Stories;
   convite aos clientes para seguir (e-mail, WhatsApp, assinatura, eventos).
5. **Busca.** Posts de contas profissionais aparecem no Google e a busca do Instagram lê o texto: primeira linha
   da legenda com a pergunta ou a palavra-chave, texto na tela, 3 a 5 hashtags específicas (o Instagram limita a 5).

**Chamada para ação.** Crescimento primeiro: "Siga @luisdornela.oficial para [benefício]" e/ou "Envie para quem
[situação]". O convite comercial ("Converse com um especialista Ludo pelo direct.") fica para posts de produto
ou de prazo, em até 1 de cada 3.

**Temas.** 70% de demanda ampla (IR, 13º, aposentadoria, dívidas, reserva, casa e financiamento, câmbio e viagem,
impostos da empresa, herança, seguros), sempre ligada a uma solução do grupo; 30% marca, bastidores e eventos.
Gancho na linguagem de quem busca, não na de quem vende. O tom segue sóbrio: nada de promessa, exagero ou isca.

**Medição.** O Make coleta todo dia às 05:10 os seguidores e os últimos 20 posts. Na Fila, atualize as métricas
só dos posts dos últimos 3 dias; às segundas, dos últimos 14. No PDCA de segunda: views em 30 dias e seguidores
contra a trajetória, mediana de views por formato, os 3 melhores e os 3 piores posts e a decisão da semana.

**Aguardando decisão do usuário (não executar sem liberação no Manual):** tráfego pago (impulsionar os melhores
Reels), vídeos do Luis feitos com IA, convite automático de collab e Trial Reels (teste com não seguidores).

**Sem atalhos:** nada de compra de seguidores, automação de seguir e curtir ou grupos de engajamento. Inflam o
número, derrubam o alcance e põem a conta em risco.

## Público (regra do usuário, 22/10/2026)
A Ludo não atende só médicos. O conteúdo fala com todos os clientes do grupo: pessoas e famílias que querem
organizar, proteger e fazer crescer o patrimônio (renda familiar acima de R$ 10 mil, a partir dos 30 anos),
profissionais liberais, empresários e empresas (BPO, CFO, contabilidade, crédito, meios de pagamento).
Médicos e profissionais da saúde são um dos segmentos (vertical Ludo Health), não o público único:
- a maioria dos posts fala com o público geral, sem citar profissão;
- post específico para a saúde só quando o tema for próprio do setor (ex.: equiparação hospitalar, PJ médica,
  eventos para médicos), como parte menor do mix (referência: até 1 em cada 4 posts); o LIAM ajusta com dados;
- varie os perfis nos exemplos e casos: família, profissional liberal, empresário, investidor, médico.

## O que é fixo (LIAM não muda)
- Compliance: sem promessa ou projeção de rentabilidade, sem recomendação de investimento específica,
  sem superlativos não comprováveis; regras de CFM, CVM, Anbima e Susep; avisos e temas proibidos da Base.
- Identidade visual (este arquivo + `marca/README.md` + `marca/ludo_templates.py`).
- Verdade: produtos e serviços só como estão na Base de Conhecimento / portfólio institucional; dados só de
  fonte oficial ou veículo de referência, confirmados em 2 fontes.
- Concorrentes: ADAPTAR estratégias vencedoras (tema, formato, gancho, horário, estrutura), NUNCA copiar texto,
  arte, slogan ou imagem.

## O que o LIAM decide (com dados, registrando no PDCA)
Formatos, pilares, temas, ganchos, layouts, horários, mix 80/20, séries,
testes A/B e a própria grade semanal abaixo. Toda mudança relevante vai para o PDCA com a evidência
(Score LIAM, P(melhor), n) e a hipótese seguinte.

## Conteúdo: útil, rico em dados e em evidência
- **Notícia em evidência × Ludo**: partir do que está em alta (mais lidas de Valor, InfoMoney, Bloomberg Línea,
  Folha/Estadão Economia, Google Notícias; posts de concorrentes fora da curva) e cruzar com um produto do
  grupo. Pergunta-guia: "o que isso muda hoje na vida financeira de uma pessoa, família ou empresa?".
- **Entretenimento útil** (o técnico vira prático e leve, sem perder a sobriedade):
  - Analogias do dia a dia: "check-up financeiro", "faxina nas contas", "manutenção preventiva do patrimônio".
    Analogias médicas ("prontuário do patrimônio", "pós-operatório do IR") só em posts para o público da saúde.
  - Mito x Verdade: 1 crença comum, 1 correção com fonte.
  - Números que contam histórias: 1 dado oficial monumental (`numero`) ou série (`grafico`).
  - Séries recorrentes: "Plantão de mercado" (contexto), "Raio-X financeiro" (casos hipotéticos de perfis
    variados: família, profissional liberal, empresário, médico), "Resumo da Semana" (sexta).
  - Bastidores e eventos com pessoas reais (sócios, time, clientes que autorizaram).
- **Humanizar**: fotos e vídeos reais da equipe, catalogados no 🎞️ Banco de mídia (Notion) pela rotina
  "LIAM – Mídias da equipe": fotos tratadas em `fotos/` (layout `foto`) e cortes de vídeo prontos em
  `fotos/cortes/` (Reels legendados, com título, rodapé e capa). Nos dados da conta, posts com pessoas/eventos
  tiveram alcance mediano ~10× maior que as artes recentes (comparação bruta, ainda misturada com a época; o LIAM
  está testando). Sempre que houver material disponível, use.
- Rico em dados, na medida: todo post se apoia em informação verificável (número, regra ou data, com
  "Fonte: ..." na legenda quando houver dado), mas no máximo 2 publicações por dia são estatísticas
  (veja "Limite de posts estatísticos").

## Estética (obrigatório)
- Usar SEMPRE `marca/ludo_templates.py` (layouts: editorial, pontos, numero, manifesto, grafico, fluxo, foto, frase; vídeo:
  reel_de_video, só com gravação real; `reel` de artes está desativado desde 26/10/2026). Não criar layouts do zero fora dele. Para reproduzir um padrão visual que funciona
  nos concorrentes (ex.: foto em tela cheia com manchete), o LIAM pode acrescentar um layout novo ao
  `ludo_templates.py`, com a paleta e as fontes da marca, e registrá-lo no PDCA como teste.
- Muito respiro. No máximo 1 ideia por arte. Títulos curtos (até ~9 palavras), 1 palavra-chave em *itálico*.
- Nada de emojis nas artes, ícones genéricos, cores fora da paleta, sombras, molduras ou "cara de template".
- Alternar fundos: papel (#f6f4ee) e marinho (#00214d); degradê azul só em manifestos.
- Rodapé assina a empresa responsável pelo tema (ex.: "Ludo Law · Ludo A&T") ou "ludogroup.com.br".

## Tom de voz
- Sóbrio, seguro, preciso. Frases curtas. Vocabulário de gestão patrimonial: estrutura, patrimônio,
  proteção, sucessão, eficiência tributária, governança, longo prazo, decisão.
- Evitar: gírias, exclamações em excesso, "imperdível", "segredo", "fique rico", promessas, superlativos.
- Emojis na legenda: no máximo 1, preferencialmente nenhum.
- Legenda: primeira linha com a pergunta ou a palavra-chave que a pessoa buscaria, 3 a 6 parágrafos curtos,
  fechamento com a chamada de crescimento ("Siga @luisdornela.oficial para ..." e/ou "Envie para quem ...") e,
  em posts de produto ou prazo (até 1 em cada 3), o convite discreto "Converse com um especialista Ludo pelo
  direct."; 3 a 5 hashtags específicas (o Instagram limita a 5).

## Pilares
1. Contexto & Mercado – notícia em evidência → impacto para pessoas, famílias ou empresas → solução do grupo.
2. Estrutura & Patrimônio – holding, sucessão, planejamento tributário, organização societária (Law, A&T, Capital).
3. Proteção – seguros, previdência, reserva, riscos da carreira e da família (Care, People).
4. Gestão da empresa – empresa, escritório, consultório ou clínica: fluxo de caixa, BPO, CFO, meios de pagamento,
   crédito (Company, Pay, CredEx). Até 22/10/2026 chamava-se "Gestão do consultório"; o motor conta os dois como um.
5. Manifesto & Marca – posicionamento, valores, ecossistema.
6. Bastidores & Eventos – pessoas reais, eventos, palestras, feiras, time (fotos e cortes do Banco de mídia).

## Grade semanal (ponto de partida; o LIAM altera quando os dados mostrarem)
| Dia | Formato principal | Pilar sugerido |
|---|---|---|
| Segunda | Carrossel (5 slides) | Contexto & Mercado (notícia da semana → impacto → solução) |
| Terça | Feed (1 arte) | Estrutura & Patrimônio |
| Quarta | Carrossel (5 slides) | Proteção ou Gestão da empresa |
| Quinta | Feed (1 arte) | Gestão da empresa / educativo |
| Sexta | Carrossel (5 slides) | Contexto & Mercado (tema da semana com prazo ou lista prática) |
| Sábado | Feed (1 arte) | Manifesto & Marca, Bastidores ou dica rápida |
| Domingo | Feed (manifesto ou reflexão) | Manifesto & Marca |

## Frequência (regra do usuário, 02/01/2027: 1 post por dia no feed; antes, 2 por dia desde 14/10/2026)
- Feed: 1 publicação por dia. Contam Feed, Carrossel e Reels com Data de hoje na Fila, inclusive os criados pelo
  usuário em outra conversa. Se já houver 1 para hoje, não crie outro. Notícia urgente entra no lugar do post
  planejado (troque ou adie), nunca como 2º.
- Escolha do post do dia, nesta ordem (a imagem do Luis vem primeiro):
  1. Reels com o Luis, com gravação real (corte do Banco de mídia, dentro do limite por pasta).
  2. Foto com frase, ou carrossel com o Luis na capa, com foto aprovada no "Padrão de imagem do Luis".
  3. Sem material aprovado dele: carrossel "para enviar e salvar" ou frase assinada por ele, o que os dados
     indicarem, sem repetir o formato do dia anterior. A grade acima vale para este caso.
- Horário: a faixa que os dados indicarem para o formato. Ponto de partida: Reels e foto com frase na noite
  (agendar 20:55, sai às 21h); carrossel no fim de tarde (agendar 17:55). O motor pode mudar a faixa com
  evidência forte.
- Com poucos cortes disponíveis, distribua-os ao longo da semana (um por dia) em vez de gastar todos de uma vez.
- Stories: continuam 2 por dia (veja "Vídeos: só com gravação real").

## Limite de posts estatísticos (regra do usuário, 28/11/2026)
- No máximo 2 publicações estatísticas por dia, somando Feed, Carrossel, Reels e Stories: tudo o que tem Data
  de hoje na Fila, inclusive itens criados pelo usuário em outra conversa e extras de notícia do dia.
  Um carrossel conta como 1, mesmo com vários slides de dados.
- Estatística = a arte ou a capa é construída em torno de números: layouts `numero`, `grafico`, `degraus` ou
  `fluxo`; carrossel de dados, indicadores ou "Resumo da Semana"; "frase com informação" cuja frase é um número
  ou percentual; Story com o dado-chave ou "o número do dia".
- Não é estatística: frase real do Luis, frase com ideia (sem número), lista prática, checklist, mito x verdade,
  manifesto, bastidores, foto, convite, institucional e Reels com vídeo real. Citar regra, data ou fonte na
  legenda não torna a publicação estatística.
- Antes de criar, conte na Fila as estatísticas de hoje; atingidas 2, o que falta é não estatístico. Notícia
  urgente com dado novo entra no lugar de uma estatística já planejada para hoje (troque ou adie), nunca como 3ª.
- Padrão sugerido: quando o post do dia for um carrossel de dado, 1 Story com o dado-chave e o outro Story com o
  Luis (foto com frase, corte ou bastidor real) ou com uma ideia sem número em destaque. Nunca uma 3ª publicação
  de número no mesmo dia.
- Registre "estatístico" ou "não estatístico" em Teste A/B, para o PDCA comparar os dois grupos.

## Vídeos: só com gravação real (regra do usuário, 26/10/2026)
- Reels e Stories em vídeo só com gravação real da pasta do Drive "Fotos e Vídeos Luis - LIAM" (cortes do
  🎞️ Banco de mídia ou `reel_de_video` com vídeo real). Sem gravação disponível, não há vídeo naquele dia.
- Proibido por ora: vídeo montado com artes, gráficos, números ou imagens estatísticas em sequência (o antigo
  "Reels de artes", função `reel`) ou com imagens geradas por IA. Esse conteúdo vira Carrossel ou Feed.
- Próxima etapa (ainda não liberada): vídeos do Luis criados com IAs de vídeo. Só quando o usuário liberar no
  Manual do LIAM.
- Stories: 2 por dia. Um chama o post do dia (pode repetir o conteúdo) e sai depois dele; o outro sai em outra
  faixa, de preferência com o Luis (foto com frase, bastidor real ou corte) ou com o tema do dia.
  Entram na fila todos os dias, mesmo antes do token da Meta: saem
  assim que o token estiver no Make. Publicados pelo cenário "LIAM – Publicador Stories" (Graph API); o
  publicador do feed ignora itens "Story".

## Luis em destaque: foto com frase (regras do usuário, 31/10/2026 e 02/01/2027)
O usuário quer humanizar mais e aparecer mais. Em 02/01/2027 pediu para colocar mais a imagem dele nos posts,
porque ela gera mais engajamento (no motor, em 01/01/2027: posts com pessoas ×1,39, P 97%; Reels ×1,54, P 94%).
Referências de estilo enviadas por ele: @rony (Rony Meisler), @g4.business e @guilhermebenchimol – foto grande
do líder + frase curta com uma palavra em destaque.
- Presença: o Luis aparece (foto real, quadro de vídeo ou corte) no post do dia e em pelo menos 1 dos 2 Stories,
  sempre que houver material aprovado no Banco de mídia. Referência: pelo menos 5 dos 7 posts da semana com a
  imagem dele.
- Onde a imagem dele entra: Reels (o vídeo e a capa), foto com frase, capa de carrossel (foto com a manchete) e
  slide de fechamento do carrossel (foto com frase ou convite para seguir).
- Sem material aprovado, ele continua presente pela frase sem foto, assinada por ele, e a rotina avisa no final
  que o post saiu sem a imagem dele e o que a equipe precisa enviar.
- "Foto com frase" (layout `frase`): no mínimo 3 por semana, como Feed avulso, capa de carrossel (01/05 + swipe)
  ou Story. O LIAM pode aumentar com os dados; para reduzir abaixo de 3, só com orientação do usuário.
  - Frase dita pelo Luis (`aspas=True`): trecho fiel da transcrição (Banco de mídia: Transcrição dos cortes e
    transcrição completa na página de cada vídeo original). Pode tirar repetições e vícios de fala; nunca
    acrescentar palavra nem mudar o sentido. `label` = origem (ex.: "Entrevista · Jovem Pan News");
    assinatura "Luis Dornela", cargo "CEO do Ludo Group".
  - Frase com informação relevante (`aspas=False`): dado, regra ou ideia do tema do dia, com fonte na legenda;
    sem aspas e sem atribuir ao Luis algo que ele não disse. Se a frase for um número ou percentual, conta no
    limite de 2 publicações estatísticas por dia.
- Imagem: fotos da equipe e quadros (fotos) tirados dos vídeos originais pela rotina de mídias (`midia.py quadros`),
  ou montagem da foto real do Luis com fundo e textos da marca (modo "topo"). Nunca rosto ou corpo do Luis gerado
  por IA (etapa ainda não liberada). Prefira foto do mesmo evento da frase; se for de outro, o `label` cita o tema,
  não o evento.
- Quadros de vídeo contam no limite de fotos da pasta (abaixo). Frases de pastas encerradas podem ser usadas com
  fotos de outras pastas.
- Fila: Layout "frase" (e "foto"); Gancho "Frase do Luis" ou "Frase"; Teste A/B indica "fala do Luis" ou
  "informação" para o motor comparar.
- Qualidade vem antes da cota: só fotos aprovadas no "Padrão de imagem do Luis" (abaixo). Sem foto aprovada,
  o Luis aparece pela frase tipográfica (`frase(None, ...)`, assinatura dele) ou por corte de vídeo real.

## Padrão de imagem do Luis (regra do usuário, 02/11/2026)
O Luis precisa aparecer bonito, confiante e comercialmente atraente, no nível dos retratos de @rony,
@guilhermebenchimol e @g4.business. Melhor um post sem foto do que uma foto fraca. Motivo: em 02/11 saiu uma
"foto com frase" com quadro de webcam da entrevista à Jovem Pan (1080x800, rosto mole, boca no meio de uma
sílaba) e o usuário reprovou.
- **Fontes, em ordem de preferência:** (1) ensaio ou fotos profissionais; (2) fotos de evento feitas por
  fotógrafo; (3) quadros do vídeo ORIGINAL gravado com câmera ou celular (lado menor ≥ 1080 px).
  **Proibido:** webcam, videochamada, entrevista remota, transmissão de TV, print de tela, quadro de corte/Reels
  já editado ou de vídeo com legenda ou letreiro embutido, foto ampliada, selfie escura.
- **Critério técnico** (`midia.py foto --retrato`, campo `retrato.aprovada`): preenche 1080x1350 sem ampliar mais
  que 5%, rosto ≥ 200 px, rosto nítido, exposição do rosto entre 80 e 190, cabeça reta (≤ 12°), rosto não muito
  de lado. `frase()` recusa foto que precise de ampliação > 1,15x.
- **Avaliação visual = Nota da imagem (0–100)**, olhando a foto inteira e o rosto ampliado (`folha --rostos`):
  expressão 25 (olhos abertos, olhar para a câmera ou para o interlocutor, boca fechada ou sorriso natural; nunca
  no meio de uma sílaba, careta, testa franzida ou olhar perdido) · luz 15 (rosto bem iluminado, sem sombra dura,
  sem estourar, pele natural) · nitidez dos olhos 15 · enquadramento 15 (rosto e tronco dominam a foto, plano
  médio ou close, espaço para a frase; corpo inteiro só em foto profissional) · postura e ângulo 10 (ereto, câmera
  na altura dos olhos; nada de câmera de baixo, papada, ombro caído) · fundo e roupa 10 (fundo limpo e sóbrio, sem
  TV ou telas, celular na mão, bagunça ou marcas de terceiros; roupa alinhada) · resolução 10.
  Nota ≥ 75 para usar; ≥ 85 para foto em tela cheia (`frase` modo "base", `foto`) e capas de carrossel.
  Qualidade no Banco de mídia: Alta = 85+, Média = 75–84, Baixa = < 75 (status "descartado" para o Luis).
- **Tratamento** (automático no `foto --retrato`): níveis, exposição do rosto, cor +4% e nitidez suave. Proibido:
  alterar traços, afinar rosto ou corpo, filtro de beleza, IA generativa ou upscale por IA no rosto, trocar fundo.
- **Quadros de vídeo:** `quadros` tira rajadas (7 quadros em 1,2 s por momento) e guarda os 2 de rosto mais
  nítido; o LIAM escolhe o de melhor expressão. Recusa vídeo com lado menor < 1080 px.
- **Capa de Reels com o Luis:** o quadro da capa passa pela mesma avaliação visual (escolha o segundo com `corte --t-capa S`).
- **Estoque baixo** (menos de 3 fotos aprovadas disponíveis): avisar o usuário no final da rotina e pedir à
  equipe fotos novas conforme o briefing de `fotos/README.md` ("Fotos do Luis").

## Referências da semana: pesquisa e post adaptado (regra do usuário, 31/10/2026)
- Toda segunda, a rotina diária escolhe os 3 posts de maior engajamento relativo da semana (📊 Concorrentes – Posts:
  curtidas + 3×comentários, dividido pela média do próprio perfil) entre concorrentes, influenciadores e perfis de
  referência de estilo, mais o que aparecer em busca pública no LinkedIn, e registra em "🎨 Referências visuais"
  (o que o post tem e a ideia para a Ludo).
- Na mesma semana saem pelo menos 2 posts adaptados dessas referências: mesma estrutura, gancho e formato, com a
  identidade visual da Ludo (templates, paleta, fontes, tom) e o estilo do Luis (foto com frase quando couber).
  Texto, imagem e dados são sempre próprios. Origem = "concorrente: @perfil", "influenciador: @perfil" ou
  "referência de estilo: @perfil", com o link do post de referência no Teste A/B. Reels de referência viram
  Carrossel, Feed ou corte real.

## Limite por pasta: até 4–5 fotos e 2–3 vídeos (regra do usuário, 19/10/2026)
Cada pasta da equipe (um evento, palestra, entrevista ou vídeo original = uma subpasta do Drive) rende no
máximo 5 fotos (ideal 4) e 3 cortes de vídeo (ideal 2) no total, somando todos os posts e Stories. Cada foto
de um carrossel conta. Repetir nos Stories o post do próprio dia não conta. Atingido o teto, a pasta está
encerrada: o restante dela vai para "descartado" no Banco de mídia. Exemplo: a pasta da Dengo (O Médico CEO,
26/09) já usou 7 fotos e 2 cortes e foi encerrada em 19/10/2026.
Sessões de gravação para Reels (subpasta `AAMMDD_Gravacao_Reels`, um take por tema): cada take é um conteúdo
diferente e rende 1 Reels e o Story dele. O limite de 3 cortes vale para evento, palestra, entrevista e podcast
(o motivo da regra é não repetir o mesmo evento); nas sessões por tema vale 1 Reels por take. Fotos seguem o
limite normal (06/12/2026).

## Imagens no estilo dos concorrentes (regra do usuário, 19/10/2026)
Com pouca foto real disponível, crie imagens e fotos como as dos posts de maior engajamento dos concorrentes e
influenciadores monitorados (📊 Concorrentes – Posts): foto editorial com manchete sobreposta, cenas de
escritório, empresa, casa e família, patrimônio e, quando o post for para a saúde, consultório; capas
fotográficas de carrossel etc. Adaptar o estilo, nunca
copiar a imagem, o texto ou a composição. As fotos geradas por IA (Canva) ficam no Banco de mídia como
"Imagem gerada (IA)": sem texto, sem logotipos, sem pessoas identificáveis e nunca apresentadas como foto real
de evento, cliente ou da equipe. A análise visual das referências fica na página "🎨 Referências visuais".

## Horários (janelas do publicador)
O Make verifica a fila só dentro de 4 janelas (feed e Stories, em cenários separados):
**07h–09h, 12h–14h, 18h–20h, 21h–23h** (America/Sao_Paulo). Ele roda exatamente no início de cada janela
(07:00, 12:00, 18:00, 21:00) e depois de hora em hora até o fim dela. Agende o post 5 minutos antes do
início da janela (06:55, 11:55, 17:55 ou 20:55) para sair na hora cheia, e use a mesma faixa em
"Faixa testada". Fora das janelas o post só sai na janela seguinte.

## Especificações técnicas
- Feed: 1 JPEG 1080x1350 → "Link da imagem".
- Carrossel: SEMPRE 5 JPEGs 1080x1350 (capa `editorial`, `foto` ou `frase` com swipe=True e page="01/05"; slides 02-04 com
  conteúdo; 05 fechamento `manifesto` ou CTA) → "Link da imagem" (slide 1) + "Slide 2" a "Slide 5".
- Reels de artes (`reel`): desativado desde 26/10/2026 (regra do usuário: vídeo só com gravação real).
- Reels com vídeo real: corte pronto do Banco de mídia, usado como está (Link → "Link do vídeo", Capa → "Link da
  imagem", Layout "video"); ou `reel_de_video("fotos/<video>", "posts/...mp4", title=[...], duracao=...)`.
  Duração ideal de 20 a 45 s (máximo 60), com a pergunta ou a afirmação nos 2 primeiros segundos.
- Story: 1 JPEG 1080x1920 (set_formato("story"); layouts editorial, numero, foto, frase, manifesto) → "Link da imagem",
  ou vídeo 9:16 de 3 a 60 s, só com gravação real → "Link do vídeo" (+ capa em "Link da imagem"). Formato "Story" na Fila. Sem link,
  enquete ou figurinhas pela API: a arte se explica sozinha (ex.: dado-chave + "post completo no perfil").
- Vídeos: até 18 MB por arquivo (o jsDelivr não serve arquivos acima de 20 MB).
- Reels → "Link do vídeo" (URL jsDelivr com o hash do commit:
  https://cdn.jsdelivr.net/gh/ludogroup/ludo-instagram@<sha>/posts/<arquivo>.mp4); capa = primeiro quadro em JPEG
  → "Link da imagem" (raw GitHub).
- Links de imagens (JPEG): https://raw.githubusercontent.com/ludogroup/ludo-instagram/main/posts/<arquivo>.jpg
- Fila: preencher sempre Pilar, Layout, Gancho, Origem, Tema / empresa, Faixa testada e Teste A/B (hipótese).
  São as variáveis que o LIAM aprende.

## Fotos e vídeos da equipe (pasta do Google Drive → Banco de mídia)
- A equipe coloca fotos e vídeos (inclusive palestras inteiras) na pasta do Google Drive "Fotos e Vídeos Luis - LIAM",
  uma subpasta por evento: `AAMMDD_Evento_Tema` (ex.: `260926_Palestra Dengo_O Médico CEO`). Opcional: um
  `contexto.txt` na subpasta com quem aparece e o que foi o evento. Nomes só entram na legenda se estiverem
  escritos ali ou em 💡 Sugestões Instagram.
- A rotina "LIAM – Mídias da equipe" (11:47 e 17:47, com o Mac ligado e o app Claude aberto) trata o que for novo
  com `liam/midia.py`:
  - fotos: JPEG sem EXIF/GPS em `fotos/`, com foco (rosto), qualidade e descrição; as 5 melhores da pasta entram
    no Banco de mídia como "disponível", as demais como "descartado";
  - quadros de vídeo: fotos do Luis tiradas dos vídeos originais (`quadros`, em rajadas), nos momentos das
    melhores frases, tratadas como fotos (`foto --retrato`; contam no limite da pasta) e catalogadas como Tipo
    "Foto", título "Quadro de vídeo – ...", só se passarem no "Padrão de imagem do Luis";
  - vídeos: transcrição (Whisper), no máximo 3 cortes de 20 a 60 s por pasta (ideal 2), Reels 1080x1920 com recorte que
    acompanha o rosto, legendas na identidade Ludo, título e capa em `fotos/cortes/`; cópia dos cortes em
    `_LIAM/cortes` dentro da própria pasta do Drive (a equipe vê o resultado).
- A rotina diária escolhe no Banco de mídia (Status "disponível") e marca o item como "usado" ao agendar o post.
- O repositório é público: só material adequado ao Instagram e com autorização de quem aparece.
  Arquivos anexados no Notion não são lidos pelo LIAM.
