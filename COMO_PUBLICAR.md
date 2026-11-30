# Como publicar (GitHub + Make)

1. Salve a arte em JPEG (o Instagram só aceita JPEG): `Image.open(png).convert("RGB").save("fila/AAAA-MM-DD_N.jpg", quality=92)`
   e a legenda em `fila/AAAA-MM-DD_N.txt`. Use `_jogo_...` no nome para posts de jogo (ex. `2026-12-06_jogo_apito.jpg`).
2. Commit e push para `main` (`git -c push.negotiate=true push`). Espere ~5 s e confira que
   `https://raw.githubusercontent.com/tecontoemumminuto-cyber/plantao-do-urubu/main/fila/<arquivo>.jpg` responde 200 image/jpeg.
3. Publique com o conector do Make: `scenarios_run` com `scenarioId` **7242205**, `responsive: true` e
   `data = {"image_url": <link raw acima>, "caption": <legenda>, "post_instagram": true, "post_facebook": true}`.
   O cenário publica no Instagram @plantaodourubu e na Página Plantão do Urubu.
4. Confira: `executions_get` deve ter `status` 1 (SUCCESS) e 3 operações (Instagram + download + Facebook).
   Se falhar, veja `executions_get-detail`. Se só um destino falhou, rode de novo só para ele
   (`post_instagram`/`post_facebook` = false no que já saiu). Nunca publique o mesmo post duas vezes no mesmo destino.
5. Mova o post publicado: `git mv fila/<arquivo>.* publicados/`, commit e push.
6. Publique um post de cada vez, com uns 2 minutos entre eles.
7. Resumo final curto (notificação do celular): o que foi publicado, o que falhou e por quê.
