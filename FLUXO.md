# Fluxo automático do Plantão do Urubu

Página de torcedor do Flamengo **@plantaodourubu** (Instagram + Página do Facebook "Plantão do Urubu") do Marcos.
Tudo em português do Brasil. Fuso do Marcos: America/Cuiaba. Horários nas artes: sempre de Brasília.
O Marcos aprovou publicação automática (sem revisão prévia). Nunca invente fatos, placares, datas ou números.

## Estrutura do repositório
- `modelo/template.py` → post de NOTÍCIA com foto: `gerar_post(dict, saida)`; campos `foto`, `credito` ("Foto: Nome / Agência"),
  `titulo` (com o destaque entre [colchetes] em vermelho), `linha_fina`, `fonte`, `tag="PLANTÃO"`, `mascote`.
- `modelo/template_jogo.py` → posts de JOGO sem foto: `escalacao(...)`, `guerra(...)`, `apito(...)` (ver docstring).
- `mascotes/` → 01 reporter (padrão), 02 comemorando (vitória/título/contratação), 03 guerreiro (dia de jogo),
  04 determinado (escalação/véspera), 05 óculos (números/dinheiro/história), 06 pensativo (rumor/empate),
  07 desespero (derrota/lesão/DM), 08 apontando (enquete/chamada).
- `fila/` → posts prontos. `publicados/` → já publicados (consulte para não repetir assunto).
- Rode os modelos de dentro de `modelo/` (eles acham `../mascotes`). Fontes Anton/Inter/Noto já existem no ambiente.

## A. Notícias (segunda a sexta)
1. Pesquise notícias do Flamengo das últimas 24h (WebSearch: site oficial flamengo.com.br/noticias/futebol, ge, ESPN, Lance, NETFLA, Record).
   Escolha as 2 mais fortes e confirmadas (desde 08/12/2026 são só 2 notícias por dia: o 3º post do dia virou o reel das 19h, publicado pelo Make sozinho) que não estejam em `publicados/`. Rumor só deixando claro (mascote 06).
2. Foto relacionada: prefira a foto oficial da notícia no site do Flamengo (arquivo em storage.googleapis.com/crf-strapi-media-prd;
   crédito na legenda da figura, ex. "Gilvan de Souza / CRF"). Sem foto oficial, use a foto da própria matéria (ex. s2-ge.glbimg.com)
   com o crédito que aparece lá. Baixe com curl. Se o download for bloqueado pela rede, NÃO gere essa notícia: avise no resumo final
   que os domínios de foto precisam ser liberados em Configurações → Capacidades.
3. Gere a arte com `template.py`, abra o PNG para conferir (nada sobreposto/cortado).

## B. Jogos (todos os dias)
Veja na agenda (site oficial "Agenda do futebol profissional", ge, ESPN) se há jogo do Flamengo HOJE ou AMANHÃ.
- AMANHÃ → `escalacao(...)` provável (fonte + dúvidas no campo obs).
- HOJE → `guerra(...)` (adversário, "DIA • HORA", competição/rodada, estádio, onde assistir). Depois crie 2 tarefas agendadas de
  execução única (create_trigger com run_once_at, notifications push), com prompt: "Siga o FLUXO.md do repositório
  tecontoemumminuto-cyber/plantao-do-urubu, parte <ESCALAÇÃO CONFIRMADA | APITO FINAL> do jogo <X> de <data/hora>":
  (1) ~55 min antes: escalação oficial com `escalacao(..., confirmada=True)` (tentar de novo até o início se não saiu);
  (2) ~2h05 depois do início: `apito(...)` com placar, gols, destaque e resumo (tentar de novo se não terminou).
  Antes, confira com list_triggers se já existem tarefas para esse jogo.

## C. Legenda
Abre com emoji + "PLANTÃO DO URUBU" + emoji; 2 a 4 linhas curtas com os fatos (marcadores com emoji); pergunta para os
comentários com 👇; "📰 Fonte: ..." e, se houver foto, "📸 Foto: ..."; hashtags #Flamengo #Mengão #CRF + 1 a 3 específicas
+ #PlantãoDoUrubu. Máx. 2200 caracteres.

## D. Publicação (ver COMO_PUBLICAR.md)
