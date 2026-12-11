# Reels "Arquivo Rubro-Negro" do Plantão do Urubu

Série de reels animados (60 a 90 s, 9:16) com curiosidades e histórias do Flamengo, estilo documentário com motion graphics,
sem apresentador. O Marcos grava a narração; o vídeo é montado pelo motor desta pasta. Publicação: 1 reel por dia às 19h
(America/Cuiaba), no Instagram @plantaodourubu e na Página do Facebook Plantão do Urubu, sem revisão prévia (aprovado em 08/12/2026).

## Fila
- `fila/NN_assunto.mp4` + `fila/NN_assunto.txt` (legenda). NN = ordem de publicação (01, 02, 03...).
- `publicados/` = reels já publicados.

## Publicação diária (tarefa agendada das 19h)
1. Pegue o arquivo de MENOR número em `fila/` que tenha .mp4 e .txt. Se a fila estiver vazia, não publique nada e avise
   na notificação: "Fila de reels vazia: grave e mande os próximos áudios".
2. Link público do vídeo (o .mp4 precisa ter menos de 20 MB): use o jsDelivr com o hash do último commit, que entrega o
   arquivo como video/mp4: `https://cdn.jsdelivr.net/gh/tecontoemumminuto-cyber/plantao-do-urubu@<HASH>/reels/fila/<arquivo>.mp4`
   (`<HASH>` = `git rev-parse HEAD` depois do clone). Se o Make falhar ao baixar esse link, tente uma vez com o link raw:
   `https://raw.githubusercontent.com/tecontoemumminuto-cyber/plantao-do-urubu/main/reels/fila/<arquivo>.mp4`.
3. Make, cenário **7242205** (`scenarios_run`, `responsive: true`), com
   `data = {"media_type": "reel", "video_url": <link>, "caption": <texto do .txt>, "post_instagram": true, "post_facebook": true}`.
   Se o cenário estiver inativo, `scenarios_activate(7242205)` e tente de novo uma vez.
4. Confira com `executions_get`/`executions_get-detail` que saiu nos dois (reel do Instagram e reel do Facebook).
   Se só um destino falhou, rode de novo só para ele (o outro = false). Nunca publique o mesmo reel duas vezes no mesmo destino.
5. `git mv` o .mp4 e o .txt para `publicados/`, commit e push (`git -c push.negotiate=true push`).
6. Notificação curta: "🎬 Reel publicado: <assunto>" + o que falhou, se falhou. Diga também quantos reels restam na fila.

## Legenda (modelo)
Emoji + "PLANTÃO DO URUBU" + emoji; 1 frase-gancho; 2 a 3 marcadores com emoji e os fatos; pergunta para os comentários com 👇;
hashtags #Flamengo #Mengão #CRF + 2 a 3 do tema + #PlantãoDoUrubu. Só fatos confirmados.

## Produção (quando o Marcos mandar os áudios)
- Áudios numerados (02.mp3, 03.mp3...) na pasta do PC `C:\Users\User\Desktop\EDIÇÃO AUTOMATIZADA\PLANTÃO DO URUBU\Vídeos\audio`
  (trilha padrão: `audios/trilha.mp3`, mixada ~16 dB abaixo da voz).
- `motor/align.py AUDIO TEXTO SAIDA.json` casa o texto da narração com o áudio (pausas + sílabas).
- `motor/render01.py` é o modelo do 1º vídeo (cenas, legenda karaokê, fundo, grão, banner final `icones/png/banner_plantao.png`).
  Para cada vídeo novo, copie e troque só as funções de cena; mantenha fundo, cores, fontes, legenda e encerramento.
- Cores: fundo #0E0E0E, vermelho #D7141A, branco #F4F1EA, dourado #D9A441. Fontes: Anton (títulos) e Montserrat (textos).
- Sem imagens reais de jogos nem escudos. Visual v2 (aprovado em 11/12/2026): ícones vetoriais com volume e sombra em
  `motor/icones2/` (gerados por `motor/icons2.py`), 4 ilustrações 3D feitas com IA em `motor/ia/` (taça, estádio, camisa 10, barco;
  sem escudo e sem rosto de jogador) e o mascote 3D de `mascotes/` reagindo no canto de baixo (lista `base.MASCOTE` em cada renderNN.py).
  O `base.icon()` procura nessa ordem: substituições (IA/mascote) → icones2 → icones (v1). Créditos do vidIQ são limitados:
  só gerar ilustrações novas com o OK do Marcos.
- Saída: H.264 1080x1920 30 fps (crf 22, maxrate 4M), AAC 128k 48 kHz, `-movflags +faststart`, menos de 90 s e menos de 20 MB.

> **PAUSADO em 11/12/2026 a pedido do Marcos:** os reels 02 a 07 estão em `em-revisao/` enquanto os ícones e elementos são refeitos.
> Fila vazia = a tarefa das 19h não publica nada. Voltam para `fila/` quando o novo visual for aprovado.

## Roteiros e agenda do 1º lote (aprovado em 08/12/2026)
Textos de narração em `roteiros/` (só o que o Marcos lê, sem marcações). O 01 saiu em 08/12. Os áudios de 02 a 07 chegaram em
11/12 e a fila foi reordenada para o Fla-Flu de 1963 sair na véspera dos 63 anos (14/12). Ordem da fila (1 por dia, 19h):
02 Por que o urubu (11/12) · 03 O Flamengo nasceu no mar (12/12) · 04 Os 3 minutos de Lima (13/12) ·
05 O maior público da história (14/12) · 06 Zico em números (15/12) · 07 O tetra da Libertadores (16/12).
Os números da fila (NN) seguem a ordem de publicação; os roteiros e os áudios brutos (`audios/brutos/NN.mp3`) mantêm a numeração original.
Motor: `motor/base.py` (comum a todos) + `motor/renderNN.py` (cenas de cada vídeo, numeração do roteiro) + `motor/montar.sh NN slug`
(renderiza e mixa: voz normalizada em -16 LUFS, trilha 16 dB abaixo). Alinhamentos em `motor/alignNN.json`.
Fatos-base (já conferidos): urubu solto em 1969 em Fla x Botafogo, vitória 2x1, mascote anterior Popeye · fundação 17/11/1895, festa no
15/11, azul e ouro trocado por rubro-negro em 1896, futebol em 1911 com dissidentes do Fluminense, 1º Fla-Flu 1912 (Flu 3x2) ·
Lima 23/11/2019: Borré 14', Gabigol 89' e 90+2', 1ª final única, Brasileiro confirmado no dia seguinte · Zico: 508 gols (~730 jogos),
333 no Maracanã, 19 em Fla-Flu · tetra: 1981, 2019, 2022 (Guayaquil, Gabigol 45+3', campanha invicta), 2025 (Lima, 29/11, Danilo de
cabeça após escanteio de Arrascaeta, 1x0 Palmeiras) · Fla-Flu 15/12/1963: 194.603 pessoas, 0x0, Marcial, fim de jejum de 7 anos, Zico com 10 anos na arquibancada.
