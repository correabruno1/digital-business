---
name: weekly-cycle
description: Ciclo semanal autônomo da operação (D-016) — analisa resultados, produz e revisa um lote de 7 vídeos narrados, aprova automaticamente o que passar na revisão, abastece a fila do YouTube, separa o lote do TikTok e gera o relatório semanal. Use quando a tarefa agendada semanal disparar ou o usuário pedir "rodar o ciclo semanal".
---

# Ciclo semanal (piloto automático)

Rode do começo ao fim **sem pedir confirmação**: o usuário autorizou (D-016). Pare e registre no relatório apenas o que exigir o usuário (preço, cadastro, credencial, compra).

## 0. Preparar
1. Estar na raiz do repositório `correabruno1/digital-business` (se não houver clone: `git clone https://github.com/correabruno1/digital-business`). `git pull`.
2. Conferir a voz: `~/.local/share/piper/pt_BR-faber-medium.onnx` existe e `python3 -m piper` funciona. Se faltar, siga o setup do ambiente (pip install piper-tts + download do modelo). Se a voz não estiver disponível, gere os vídeos **sem** `fala` e registre isso no relatório.
3. Ler `PROJECT_STATUS.md`, `DECISIONS.md` (últimas 5), `publishing/queue-youtube.csv`, `data/analytics/*.csv`, `publishing/published/`.
4. Semana: `AAAA-Www` (ISO). Próximo número de peça = maior NN existente em `publishing/` + 1.

## 1. Aprender com os dados (growth-analyst)
- Se houver linhas novas em `data/analytics/content-metrics.csv` ou vídeos `publicado` na fila: delegue ao `growth-analyst` → `reports/weekly/AAAA-Www-analise.md` (só números reais).
- Sem dados: registre "sem métricas novas" e siga com ângulos diversificados.

## 2. Brief do lote (orquestrador)
Crie `workspace/scripts/AAAA-MM-DD-brief-lote<N>.md` herdando as regras de `workspace/scripts/2026-12-16-brief-teste-ciclo2.md` e `2026-12-16-brief-lote2.md`:
- **7 vídeos** (1 por dia de YouTube), canal principal `youtube-shorts`, reaproveitáveis no TikTok.
- Oferta: se `PROJECT_STATUS.md` tiver o **link de venda do produto próprio** ativo, 4 peças levam ao produto (ângulos de `workspace/sales-pages/mes-no-controle/brief-mensagem.md`), 1 a livro, 2 sem oferta. Sem link ativo: 3 livros (`me-poupe`, `casais`), 4 sem oferta.
- Priorize ângulos que performaram (análise do passo 1); não repita temas já publicados.

## 3. Produção (content-factory)
Delegue a **um** `content-factory` (se o tipo de agente não existir, use `general-purpose` mandando ler `.claude/agents/content-factory.md`):
- Peças `.md` em `publishing/drafts/` e spec `workspace/scripts/videos-lote<N>.json` no formato de `videos-lote2.json`, **com o campo `fala` em cada cartão** (texto narrado daquele cartão, natural, 1–3 frases; soma ~35–45 s).
- No Shorts a fala diz "link no perfil do canal"; legendas com aviso de afiliado/`#publi` e frase da Amazon quando houver livro.

## 4. Revisão e aprovação automática (quality-reviewer)
1. Delegue a **um** `quality-reviewer` → `reports/daily/AAAA-MM-DD-revisao-lote<N>.md`.
2. Peças com bloqueante: devolva ao content-factory **uma vez**. Persistindo → mova para `publishing/failed/` com o motivo.
3. Peças sem bloqueante → `git mv` para `publishing/approved/`, `status: approved` (aprovação automática D-016).

## 5. Vídeos e filas (orquestrador)
1. Remova do spec as peças reprovadas e rode `python3 scripts/render_cards.py video workspace/scripts/videos-lote<N>.json publishing/approved/video`.
2. Confira com `ffprobe` que cada vídeo tem vídeo + áudio e 20–60 s.
3. Para cada vídeo aprovado, acrescente uma linha `pendente` em `publishing/queue-youtube.csv`:
   - `video`: caminho relativo do .mp4; `titulo`: até 90 caracteres + ` #shorts`;
   - `descricao`: legenda da peça + "Link no perfil do canal." + (se houver oferta) aviso de afiliado e "Como Associado da Amazon, eu ganho com compras qualificadas." + "Não é recomendação de investimento.";
   - `tags`: hashtags sem `#`, separadas por `|`.
4. TikTok (manual em lote, D-016): liste os vídeos da semana em `publishing/tiktok/AAAA-Www.md` com arquivo, legenda pronta e qual link deixar na bio.

## 6. Relatório e registro
1. `reports/weekly/AAAA-Www.md`: peças produzidas/aprovadas/reprovadas, fila do YouTube (pendentes, publicados, **erros** com o texto), resultado da análise, **ações pendentes do usuário** (no topo, curtas), custos (R$ 0 salvo indicação).
2. Atualize `PROJECT_STATUS.md` (histórico) e, se houve decisão, `DECISIONS.md`.
3. `git add -A && git commit` (mensagem: `Ciclo semanal AAAA-Www: lote <N>`) e `git push` (com retry).

## Limites
- 1 content-factory + 1 quality-reviewer (+1 retrabalho) + no máximo 1 growth-analyst por ciclo.
- Nunca: alterar preço, criar contas, usar credenciais, comprar, enviar mensagens, publicar no TikTok, inventar números.
