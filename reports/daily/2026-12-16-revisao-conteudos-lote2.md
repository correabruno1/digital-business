item: publishing/drafts/2026-12-16-l2-01 a l2-14 (lote 2, 14 peças)
parecer: AJUSTES NECESSÁRIOS (nenhum bloqueante de conteúdo; 3 peças com ajuste obrigatório antes de renderizar/aprovar)
bloqueantes: []
fontes verificadas: nenhuma necessária. Nenhuma peça traz dado numérico ou fato externo (taxas, estatísticas, vendas). Os números usados (48 horas, 15 minutos, 5 minutos, "1 mês") são parâmetros de exercício, não afirmações factuais. Verificado por busca em todos os arquivos: sem nomes de bancos/apps, sem "empréstimo/consignado", sem "garantia", sem renda extra, sem trechos dos livros.

## Resumo por peça

| Peça | Oferta | Veredito |
|---|---|---|
| 01 fatura-sinais | sem-oferta | APROVADA |
| 02 lista-dividas-5min | sem-oferta | APROVADA |
| 03 gastos-invisiveis | me-poupe | APROVADA |
| 04 pagar-minimo | sem-oferta | APROVADA |
| 05 meio-a-meio-proporcional | casais | APROVADA |
| 06 reserva-pouco | sem-oferta | APROVADA |
| 07 negociar-4-perguntas | sem-oferta | AJUSTES (2 títulos de cartão > 45 caracteres) |
| 08 dia-do-pagamento | me-poupe | AJUSTES (frase de prazo/resultado) |
| 09 compra-por-impulso | sem-oferta | APROVADA |
| 10 reuniao-financeira-casal | casais | APROVADA |
| 11 metodo-envelopes | sem-oferta | APROVADA |
| 12 erros-primeira-vez | me-poupe | APROVADA |
| 13 mercado-4-habitos | sem-oferta | APROVADA |
| 14 primeira-meta-casal | casais | AJUSTES (falta aviso "não é recomendação de investimento") |

Bloqueantes: nenhum.

## Verificações aplicadas a todas as peças (resultado)
- Formato parseável: todas têm `Falado: "..."` no Gancho e faixas `- **A–Bs** — "fala"`, com a 0–3s como "Gancho (acima)". Faixas contíguas, sem buracos.
- Durações: soma dos `dur` do json = fim da última faixa em todas as 14 (40, 40, 42, 40, 43, 40, 40, 44, 36, 44, 37, 43, 37, 43), e cada cartão bate com a faixa correspondente.
- Fala: contagem por faixa dentro de ~2,3 palavras/s em todas (a mais densa, 12–24s da peça 03, tem 21 palavras para 12s, folgada).
- Títulos de cartão ≤45 e `sub` ≤70: conferido por busca de padrão. Únicas violações: peça 07 (abaixo).
- Título para Shorts ≤60 com #shorts: todos OK (o mais longo, peça 08, tem 49).
- Hashtags: 4–5 em todas. #publi presente em todas as peças com oferta (03, 05, 08, 10, 12, 14).
- Aviso de publicidade nas 6 peças com oferta: bloco "Link de afiliado — posso receber comissão" no topo, fala "Publi/Link de afiliado, posso receber comissão", texto na tela, `note` no último cartão do json e legenda com "Link de afiliado — posso receber comissão. #publi Como Associado da Amazon, eu ganho com compras qualificadas." Tudo presente.
- Livros tratados como "aprofundamento, não milagre"; sem trechos protegidos; só título e autor.
- Crédito: peça 04 manda negociar antes de qualquer novo crédito, sem recomendar produto. Sem juros/taxas numéricos.
- "Não é recomendação de investimento": presente na peça 06 (fala, tela, legenda, json). Falta na 14 (ver abaixo).

## Ajustes por peça

### 07 — AJUSTES (obrigatório: o json estoura o limite de título)
1. Cartão 3 (linha do json, `dur` 12): `"title": "Terceira: qual o prazo e a data de cada parcela?"` tem 48 caracteres (limite 45). Trocar por:
   `"title": "Terceira: prazo e data de cada parcela?"` (40 caracteres).
2. Cartão 5 (`dur` 6): `"title": "Salva e comenta: qual pergunta você nunca fez?"` tem 46 caracteres. Trocar por:
   `"title": "Salva e comenta: qual pergunta nunca fez?"` (43 caracteres), mantendo `"size": 80`.
3. Opcional (cosmético): o `badge: "3"` fica sozinho num cartão que cobre as perguntas 3 e 4. Remover o badge, ou colocar `"badge": "3-4"` (confirmar se o renderizador aceita texto livre).

### 08 — AJUSTES (não bloqueante, recomendado: promessa leve de prazo/resultado)
O trecho "Em cinco minutos, você já vê para onde o dinheiro vai" promete um resultado com prazo, e a regra do brief proíbe isso. Corrigir em três pontos:
1. Roteiro, faixa 22–31s. Trocar por: `"Anote o que entrou e o que saiu. Assim fica mais fácil ver para onde o dinheiro vai."` (18 palavras, cabe nos 9s).
2. Json, cartão 4: `"sub": "em cinco minutos já dá para ver o caminho do dinheiro"` → `"sub": "assim fica mais fácil ver para onde o dinheiro vai"`.
3. Legenda: trocar "anote entradas e saídas em cinco minutos" por "anote entradas e saídas".
Opcional: no título para Shorts, "nas 24 horas" → "nas primeiras 24 horas" (cabe: 57 caracteres com #shorts).

### 14 — AJUSTES (não bloqueante, recomendado: poupar/juntar sem o aviso exigido)
A peça fala em "juntar para um passeio", que é poupar. Pela regra do brief, deve levar "isso não é recomendação de investimento". Adicionar:
1. Legenda: acrescentar ao final, antes do aviso de afiliado ou logo depois dele: "Isso não é recomendação de investimento."
2. Texto na tela: item extra, "Não é recomendação de investimento", ou usar `"note": "Isso não é recomendação de investimento."` no cartão 2 do json (o `note` já tem precedente em `videos-lote1.json`).
3. Voz: não é necessário mexer, pois a faixa 12–21s está cheia (o aviso na tela e na legenda basta). Se quiser falar, substituir a faixa 30–37s por `"Isso não é recomendação de investimento. Para aprofundar, o livro Casais Inteligentes Enriquecem Juntos, de Gustavo Cerbasi."` (17 palavras em 7s, ultrapassa 16; por isso a recomendação é só tela e legenda).

## Observações opcionais (peças APROVADAS)
- 01 e 02: os badges do json ("3" sozinho na 01; "1" e "2" na 02, enquanto o texto na tela numera 4 colunas) não batem com a numeração do texto na tela. Cosmético; remover os badges ou renumerar.
- 02: "Em poucos minutos, a situação fica visível" é descritivo do exercício, aceitável. Se quiser blindar, trocar por "A situação fica visível."
- 03: "Muitas passam despercebidas no mês" é generalização sem fonte, baixa gravidade. Sugestão: "Podem passar despercebidas no mês."
- 13: "gastar menos sem passar vontade" é a promessa mais forte entre as sem-oferta, mas não garante resultado e o gancho diz "teste". Se quiser suavizar: legenda "4 hábitos para tentar gastar menos sem passar vontade".
- Peças 03, 05, 08, 12, 14: a voz diz "Link na bio" e o json também. A "Adaptação" para Shorts manda trocar por "link no perfil do canal", mas a narração e o cartão são gerados uma vez. Se o mesmo vídeo for ao YouTube, o orquestrador deve decidir entre renderizar uma versão separada ou aceitar "link na bio" (o canal tem a descrição para o link). Não é erro da peça, e sim da cadeia de produção. Peça 10 diz só no cartão e na CTA, não na voz.
- Escopo: todos os arquivos estão em `publishing/drafts/` como `status: draft`; nada foi movido. Nenhum agente invadiu pastas fora do escopo no que foi revisado.
- Observação de fluxo: o brief do lote 1 já tinha sido aprovado; esta revisão não toca nele.

## Conclusão
11 peças prontas para revisão humana (01, 02, 03, 04, 05, 06, 09, 10, 11, 12, 13). 3 peças precisam de pequenos ajustes de texto (07, 08, 14). 07 impede a renderização limpa do vídeo (títulos longos); 08 e 14 são conformidade com o brief. Depois dos ajustes, as 14 podem ir à aprovação do usuário. Nenhum item foi editado, movido ou excluído por este revisor.
