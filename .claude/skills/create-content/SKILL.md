---
name: create-content
description: Produz um lote de peças de conteúdo (vídeo curto, carrossel, pin) a partir de um brief aprovado, revisa com o quality-reviewer e deixa em publishing/drafts/ para aprovação do usuário. Use quando o usuário pedir conteúdos para teste ou produção.
---

# Criar conteúdo

## Pré-condições
- Nicho e oferta(s) aprovados em `PROJECT_STATUS.md`.
- Um brief em `workspace/scripts/*brief*.md` ou `workspace/sales-pages/<slug>/brief-mensagem.md`. Sem brief, o orquestrador escreve um antes (público, ofertas, distribuição de peças, regras de mensagem, métrica).

## Passos
1. Delegue a **um** `content-factory` a produção do lote indicado no brief, um arquivo por peça em `publishing/drafts/` com o cabeçalho padrão do agente.
2. Delegue a **um** `quality-reviewer` a revisão do lote inteiro (um parecer por lote em `reports/daily/`), com foco em: promessas, dados sem fonte, aviso de publicidade, direitos autorais, crédito/investimento.
3. Se houver bloqueantes, devolva ao `content-factory` **uma vez** só com as peças afetadas.
4. Atualize `PROJECT_STATUS.md` e apresente ao usuário a lista de peças com o parecer. **A publicação só acontece após aprovação explícita**; o usuário (ou o orquestrador, com aprovação) move as aprovadas para `publishing/approved/`.

## Proibido
- Publicar, agendar ou mover para `approved/` sem aprovação.
- Inserir link de afiliado real que o usuário não tenha fornecido (use `{{LINK_AFILIADO}}`).

## Orçamento
Lote de até 10 peças por execução: 1 content-factory + 1 quality-reviewer (+ 1 retrabalho).
