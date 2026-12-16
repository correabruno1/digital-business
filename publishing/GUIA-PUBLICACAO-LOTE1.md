# Guia de publicação — Lote 1 (TikTok + YouTube)

Marca: **Vitrin3 Inteligente** · TikTok `@vitrin3inteligente` · YouTube `@Vitrin3Inteligente`
Arquivos: vídeos e capas em `publishing/approved/video/`; identidade em `workspace/brand/`.

## 1. Configurar os perfis (uma vez)

### TikTok
1. **Mudar para Conta Comercial** (Configurações → Conta → Mudar para conta comercial). É gratuito e é o que libera o **link clicável na bio** antes de 1.000 seguidores. Fonte: metricool.com/pt/como-colocar-link-bio-tiktok (acesso 2026-12-16). Efeito colateral: só músicas da biblioteca comercial, o que não afeta a gente porque não usamos música protegida.
2. Foto: `workspace/brand/avatar-1024.png`.
3. Nome: `Vitrin3 Inteligente`.
4. Bio (até 80 caracteres):
   `Dinheiro organizado, um passo de cada vez. Sem milagre. Links: afiliado`
5. Site/link: o link de afiliado do livro do vídeo mais recente (ver seção 3).

### YouTube
1. Foto: `workspace/brand/avatar-1024.png`. Banner: `workspace/brand/youtube-banner-2560x1440.png`.
2. Descrição do canal:
   > Organização financeira para quem está com o orçamento apertado: passos práticos, sem promessas milagrosas e sem empurrar crédito. Vídeos curtos toda semana.
   > Alguns links são de afiliado: posso receber comissão se você comprar, sem custo extra para você. Como Associado da Amazon, eu ganho com compras qualificadas. Nada aqui é recomendação de investimento.
3. **Links do canal** (Personalizar canal → Informações básicas → Links): adicionar os 2 links de afiliado (*Me Poupe!* e *Casais Inteligentes*). **Nos Shorts, links na descrição e nos comentários não são clicáveis.** O caminho clicável é o link no perfil do canal. Fonte: support.google.com/youtube/thread/273063774 (acesso 2026-12-16).

## 2. Narração (os vídeos saem sem voz)
Os vídeos são cartões com o texto na tela, sincronizados com o roteiro de cada peça (arquivo `.md` com o mesmo número em `publishing/approved/`).
- **Opção A (recomendada):** no editor do TikTok/YouTube, use **Narração** e leia o "Roteiro falado" da peça. Voz própria passa mais confiança.
- **Opção B:** use a **Conversão de texto em fala** nativa do app.
- Trilha: só a biblioteca do próprio app (comercial/livre). Nunca música protegida.

## 3. Links de afiliado
| Livro | TikTok (`achadinhostt-20`) | YouTube (`achadinhosyt-20`) |
|---|---|---|
| Me Poupe! | https://www.amazon.com.br/dp/6555640782?tag=achadinhostt-20 | https://www.amazon.com.br/dp/6555640782?tag=achadinhosyt-20 |
| Casais Inteligentes Enriquecem Juntos | https://www.amazon.com.br/dp/8543101433?tag=achadinhostt-20 | https://www.amazon.com.br/dp/8543101433?tag=achadinhosyt-20 |

O ID `vitrin3inteli-20` fica reservado (padrão da conta) para Instagram/Pinterest ou para uma página de links futura. Não use nos canais acima, para não misturar a medição. Fonte da verdade: `data/affiliate-offers/links.csv`.
**Antes de publicar:** abra cada link uma vez no navegador e confira se cai no livro certo.

**Regra que importa:** a conta de Associado precisa de **3 vendas qualificadas em até 180 dias** após a inscrição, ou é encerrada. Fonte: amazon.com.br/b?node=104007590011 (FAQ Creator University, acesso 2026-12-16).

## 4. Ordem de publicação sugerida
| Dia | Canal | Vídeo | Link na bio/canal |
|---|---|---|---|
| 1 | TikTok | `01-tiktok-para-onde-foi-meu-salario.mp4` | sem link (valor puro) |
| 1 | YouTube Shorts | `04-shorts-contas-atrasadas.mp4` | — |
| 2 | TikTok | `02-tiktok-3-ideias-me-poupe.mp4` | bio → *Me Poupe!* (tag TikTok) |
| 3 | YouTube Shorts | `02-...me-poupe.mp4` (reaproveitado) | links do canal |
| 4 | TikTok | `05-tiktok-dinheiro-a-dois-casais.mp4` | bio → *Casais Inteligentes* (tag TikTok) |
| 5 | YouTube Shorts | `05-...casais.mp4` (reaproveitado) | links do canal |
| 6 | TikTok | `04-shorts-contas-atrasadas.mp4` (reaproveitado) | mantém o último |
Legenda e hashtags: copie da peça `.md` correspondente. Use a capa `*-capa.png` quando o app pedir. No YouTube, a frase "link na bio" do vídeo vale para "link no perfil do canal": escreva isso na descrição.

## 5. Depois de publicar
1. Mova o `.md` da peça para `publishing/published/` e anote no topo: `url_post:` e `data_publicacao:`.
2. Depois de 7 dias, preencha `data/analytics/content-metrics.csv`: visualizações, cliques e vendas do painel do Associados, filtradas por ID de rastreamento.
3. Avise o orquestrador para rodar o growth-analyst.

## Não fazer
- Não publicar as peças 09–10 (curso) antes de confirmar a turma aberta.
- Não remover o aviso de afiliado nem o `#publi`.
- Não usar capa de livro ou trecho do livro sem permissão.
