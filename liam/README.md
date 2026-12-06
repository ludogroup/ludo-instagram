# LIAM – motor de aprendizado

LIAM (Ludo Inteligência Artificial de Marketing) decide o conteúdo do Instagram com base em dados:
dos próprios posts e dos concorrentes. Este script é a parte "machine learning" do ciclo PDCA.

- **Meta do usuário (06/12/2026)**: 100 mil visualizações na janela móvel de 30 dias e 20 mil seguidores até
  julho de 2027 (alvo interno: 30/06/2027). O relatório abre com o **Painel da meta**: views dos posts dos
  últimos 30 dias, seguidores, alvo do dia na trajetória mês a mês (`TRAJETORIA` em `liam.py`), o que falta e o
  ritmo necessário. Estratégia: seção "Meta e estratégia de crescimento" de `marca/ESTRATEGIA.md` e do Manual.
- **Score LIAM** de cada post: 100 = mediana dos últimos 30 posts próprios maduros (200 = o dobro).
  Pontos = visualizações + 30·compartilhamentos + 15·salvamentos + 10·comentários + 3·curtidas
  + 50·seguidores ganhos + 5·visitas ao perfil (1 ponto = 1 visualização). Até 05/12/2026 a fórmula era
  0,05·alcance + curtidas + 2·comentários + 3·salvamentos + 4·compartilhamentos + 5·seguidores + 0,5·visitas:
  os Scores gravados na Fila antes de 07/12/2026 estão na escala antiga; o motor recalcula todos a cada execução.
- **Efeitos**: regressão bayesiana conjunta (formato, pilar, gancho, layout, tema, origem, faixa,
  dia, humano), com peso maior para posts recentes, controle de época (fase LIAM × histórico)
  e ponto de partida vindo dos concorrentes.
- **Decisão**: Thompson sampling (explora o que tem pouca evidência; abandona o que já perdeu).
  Formato e pilar seguem a grade de `marca/ESTRATEGIA.md`, salvo evidência forte
  (P(melhor) ≥ 80% com n ≥ 4).
- **Concorrentes**: índice = engajamento do post ÷ mediana do próprio perfil. Índice alto =
  estratégia vencedora para ADAPTAR (tema, formato, gancho, horário), nunca copiar texto ou arte.

Os dados ficam fora do Git (`liam/dados/` e `liam/saida/` estão no .gitignore; o repositório é público).

## Uso diário (rotina LIAM)

1. Rode as 3 consultas abaixo com a ferramenta de SQL do Notion (`notion-query-data-sources`) e salve
   cada resultado, como veio, em `liam/dados/fila.json`, `liam/dados/metricas.json` e
   `liam/dados/concorrentes.json`.
2. `python3 liam/liam.py --fila liam/dados/fila.json --metricas liam/dados/metricas.json --concorrentes liam/dados/concorrentes.json --data AAAA-MM-DD`
   (`--data` = dia do post que será criado).
3. Leia `liam/saida/relatorio.md` (painel da meta, diagnóstico, efeitos, plano sugerido, radar de concorrentes).
   `liam/saida/scores.json` traz o Score LIAM e as métricas de cada post para gravar na Fila;
   `liam/saida/recomendacao.json` traz o painel em `meta`.
   Opcional (variação de seguidores em 7 e 28 dias no painel): salve o histórico das linhas PERFIL em
   `liam/dados/perfil.json` e acrescente `--perfil liam/dados/perfil.json`. Use o modo "rows" de
   `notion-query-data-sources` (não gasta a cota de SQL): data source d1d8ac53-e8aa-4d0c-91fb-b0ead7034cdf,
   filtro `Post ID` = "PERFIL", ordem `Coletado em` decrescente, limite 40, propriedades `Post ID`, `Métricas`
   e `Coletado em`. O motor aceita o resultado como vier (SQL ou rows).
4. Posts de teste, duplicados ou publicados por engano: acrescente o ID em `liam/excluidos.txt`.

### Consulta 1 – Fila (características + resultados)
```sql
SELECT "ID do post" AS post_id, "date:Data:start" AS data, Formato AS formato, Pilar AS pilar, Layout AS layout, Gancho AS gancho, Origem AS origem, "Tema / empresa" AS tema, "Faixa testada" AS faixa, "Teste A/B" AS teste_ab, Alcance AS alcance, Curtidas AS curtidas, "Comentários" AS comentarios, Salvamentos AS salvos, Compartilhamentos AS compart, "Seguidores ganhos" AS seguidores, "Visitas ao perfil" AS visitas, "Visualizações" AS views, "date:Métricas em:start" AS metricas_em, "Título" AS titulo, Status AS status FROM "collection://f10340ae-785a-44ea-aca0-6a30fd6523b9" WHERE Status = 'publicado' AND "ID do post" IS NOT NULL
```

### Consulta 2 – Métricas (última coleta de cada post + linha PERFIL com seguidores)
```sql
SELECT m."Post ID" AS post_id, m."date:Data do post:start" AS data_post, m.Tipo AS tipo, m.Curtidas AS curtidas, m."Comentários" AS comentarios, m."Métricas" AS metricas, substr(m.Legenda,1,100) AS legenda, m."date:Coletado em:start" AS coletado FROM "collection://d1d8ac53-e8aa-4d0c-91fb-b0ead7034cdf" m JOIN (SELECT "Post ID" AS pid, MAX("date:Coletado em:start") AS mx FROM "collection://d1d8ac53-e8aa-4d0c-91fb-b0ead7034cdf" GROUP BY "Post ID") x ON m."Post ID" = x.pid AND m."date:Coletado em:start" = x.mx
```

### Consulta 3 – Concorrentes (últimos 60 dias, última coleta de cada post)
```sql
SELECT c.Perfil AS perfil, c."Post ID" AS post_id, c."date:Data:start" AS data, c.Tipo AS tipo, c.Curtidas AS curtidas, c."Comentários" AS comentarios, c."Visualizações" AS views, substr(replace(c.Legenda, char(10), ' '), 1, 110) AS legenda, c.Link AS link FROM "collection://cc55fb12-4ac8-4bc4-bb2d-460eda105553" c JOIN (SELECT "Post ID" AS pid, MAX("date:Coletado em:start") AS mx FROM "collection://cc55fb12-4ac8-4bc4-bb2d-460eda105553" GROUP BY "Post ID") x ON c."Post ID" = x.pid AND c."date:Coletado em:start" = x.mx WHERE c."date:Data:start" >= date('now','-60 days')
```

## Mídia da equipe (`liam/midia.py`)

Rotina "LIAM – Mídias da equipe" (11:47 e 17:47; precisa do Mac ligado com o app Claude aberto, porque a
pasta do Google Drive "Fotos e Vídeos Luis - LIAM" está no Mac). Detalhes dos comandos no cabeçalho do script.

- No Mac (shell do Cowork, chamadas de até ~180 s; prepare com `liam/preparar_mac.sh`):
  `listar` (inventário + `contexto.txt` da equipe), `audio` (Opus leve), `trecho` (HDR do iPhone vira SDR),
  `juntar` e `corte`.
- Na nuvem: `foto` (JPEG sem EXIF, foco pelo rosto com YuNet, nitidez, quase duplicadas), `folha` (folhas de
  contato para revisão), `transcrever` (Whisper via sherpa-onnx + detector de voz Silero).
- Cortes: 1080x1920, recorte que acompanha o rosto (ou moldura com fundo desfocado), legendas Manrope com números
  em azul, título nos primeiros 4 s, rodapé com logo, áudio a -14 LUFS, até 18 MB (limite do jsDelivr: 20 MB).
- Catálogo: 🎞️ Banco de mídia (Notion, data source 8231cd92-c111-48d9-b673-ccec77f69111). "Arquivo original"
  guarda o caminho dentro da pasta do Drive; é ele que evita tratar o mesmo arquivo duas vezes.

## De onde vêm os dados

- Cenário Make **"LIAM – Dados (métricas e concorrentes)"**: desde 06/12/2026 roda **todo dia às 05:10** e
  grava os seguidores (linha PERFIL) e os insights dos **últimos 20 posts próprios** (alcance, curtidas,
  comentários, salvamentos, compartilhamentos, visualizações), inclusive os que a equipe publica fora da Fila.
  Antes era semanal e só trazia os últimos 7 posts, por isso metade dos posts ficava sem métricas.
  Às segundas grava também os posts públicos (2 a 9 dias) dos perfis ativos em 🎯 Perfis monitorados
  (Business Discovery: curtidas, comentários, views).
- Fila Instagram: características de cada post (preenchidas pela rotina LIAM ao criar o post).

## Limites conhecidos

- O painel soma as views dos posts publicados nos últimos 30 dias. Não inclui Stories nem views de posts
  antigos, e a API do Make não entrega o total de visualizações da conta: o número oficial é o do painel
  profissional do Instagram. Seguidores ganhos e visitas ao perfil por post não vêm na coleta (a API não dá
  para Reels); o peso deles só conta se a métrica existir.
- Poucos posts = muita incerteza: o relatório avisa "fase de exploração" até haver 10 posts LIAM maduros.
- Concorrentes não têm alcance nem salvamentos (a API não fornece); o índice usa curtidas + 2·comentários.
- "humano" em posts antigos é inferido pela legenda/formato; nos posts LIAM vem do Layout "foto" ou "video",
  do Gancho "Bastidores" ou do Pilar "Bastidores & Eventos".
