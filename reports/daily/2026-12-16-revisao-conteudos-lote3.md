item: publishing/drafts/2026-12-16-l3-01 a l3-06 (6 videos curtos, produto proprio Kit Negocie Sem Golpe, R$ 24,90, Vitrin3 Inteligente)
parecer: AJUSTES NECESSARIOS (nenhuma peca bloqueada; 0 bloqueantes de conteudo; 1 bloqueante operacional de metadado, ver B1)
data: 2026-12-16

## Referencia usada
guia.md (10 modelos confirmados: Modelos 1 a 10; checklist antigolpe; simulador; bonus), pagina-vendas.md (planilhas em .xlsx, bonus "Contas em dia", garantia 7 dias, preco R$ 24,90), README.md. Os arquivos entrega/*.xlsx e entrega/*.pdf existem.

## Resumo dos vereditos
| Peca | Veredito |
|---|---|
| l3-01 dor-falar-credor | Aprovado com ajustes |
| l3-02 golpe-boleto-acordo | Aprovado com ajustes |
| l3-03 quanto-cabe | Aprovado com ajustes |
| l3-04 o-que-tem-no-kit | Aprovado com ajustes |
| l3-05 por-que-pagar | Aprovado com ajustes |
| l3-06 pos-acordo-planilha | Aprovado com ajustes |

## Verificacoes sem achados (todas as pecas)
- Promessas: nenhuma de quitar divida, limpar nome, score, desconto ou acordo garantido. Todas trazem "o resultado depende do credor" ou "sem promessa de desconto".
- Numeros sem fonte: nenhum. Unicos numeros sao preco (R$ 24,90, confere com a pagina de vendas), "10 modelos" (confere: guia tem 10) e o exemplo da peca 03, rotulado como ficticio.
- Urgencia artificial: nenhuma. Credito/emprestimo: nao mencionado.
- Transparencia: "Produto proprio" e "material educativo" no roteiro falado, na legenda e na descricao YouTube.
- Legenda TikTok sem URL em todas as pecas. Descricao YouTube com https://pay.kiwify.com.br/bO7zGNI em todas.
- Duracao: segmentos do roteiro e `dur` dos cards somam 42s em todas.
- Afirmacoes sobre golpe (boleto em nome de terceiro, taxa antecipada, pressa) batem com o Passo 7 do guia e nao usam estatistica, entao nao exigem fonte externa.

## Problemas comuns (as 6 pecas)

B1 (bloqueante operacional, metadado). Linha 4 de todas: `link: {{LINK_AFILIADO}}`.
- Problema: placeholder nao resolvido, e o produto e proprio, nao afiliado. Pode confundir a etapa de publicacao e sugere conteudo de afiliado.
- Correcao: trocar por `link: https://chk.eduzz.com/Q9N2AEGB01` (link do bio do TikTok, conforme pagina de vendas) ou `link: (bio)`. Registrar o Kiwify so na descricao YouTube. Conferir se os lotes anteriores usam a mesma convencao.

A1. Texto "link na bio" nas pecas com adaptacao YouTube Shorts.
- Trecho: "Adaptacao (YouTube Shorts) - Shorts: igual ao roteiro..." mantendo "Modelos prontos: link na bio" / "link na bio" na tela e na fala.
- Problema: no YouTube nao existe "bio"; a propria descricao diz "tambem no perfil do canal". Fala e tela ficam inconsistentes com a descricao.
- Correcao: na versao Shorts, trocar por "link na descricao" ou "link no perfil do canal" (tela e fala), alinhado a descricao.

A2. Aviso de publicidade (CONAR e plataforma).
- Situacao: "Produto proprio" esta presente (bom), mas fica so no ultimo trecho do video na fala.
- Correcao: manter "Produto proprio" visivel na tela na ultima card de todas (so as pecas 05 e 06-json ja tem algo parecido; hoje a peca 05 mantem "Produto proprio" na tela, as demais dizem so "Material educativo" nos cards). Ativar tambem o rotulo de conteudo promocional/"Sua marca" do TikTok ao postar (acao do usuario).

A3. Inconsistencia de documentacao do produto (fora das pecas, mas afeta a revisao).
- README.md (v0.2) ainda descreve planilhas Google Sheets com link /copy; a pagina de vendas e as pecas dizem .xlsx, e os arquivos .xlsx existem em entrega/.
- Correcao: atualizar o README para .xlsx (responsavel: product-creator/orquestrador). As pecas estao corretas.

## Por peca

### l3-01 dor-falar-credor: aprovado com ajustes
- Conteudo coerente com guia (Modelos 1, 3, 7; protocolo e proposta por escrito). Roteiro, tela, cards e descricao consistentes.
- Ajuste: tela 5 e card 5 dizem "Modelos prontos: link na bio" sem "produto proprio"/preco. Correcao: card 5 sub "Produto proprio · material educativo".
- Ajuste: o roteiro diz "Se o credor so fala por telefone, peca que mande tudo pelo canal oficial". Aceitavel; sugestao opcional de acrescentar "e anote o protocolo" (o texto na tela 3 ja fala de protocolo, a fala nao). Trecho exato: "peca que mande tudo pelo canal oficial" -> "peca que mande tudo pelo canal oficial e anote o protocolo".
- Ver B1, A1, A2.

### l3-02 golpe-boleto-acordo: aprovado com ajustes
- Ajuste (consistencia): tela 5 diz "Confirme no canal oficial: link na bio", mas o card 5 diz "Checklist completo: link na bio" e o CTA fala do kit. "link na bio" ao lado de "canal oficial" pode levar o espectador a achar que o link da bio e o canal oficial do credor. Trecho exato: "Confirme no canal oficial: link na bio". Correcao: "Confirme no canal oficial do credor" na tela 4/5 e "Checklist completo no kit: link na bio" na ultima tela, igual ao card.
- Ajuste (precisao): guia admite que boleto pode vir de empresa de cobranca confirmada pelo credor. Trecho: "em nome de outra pessoa ou de uma empresa que voce nao reconhece? Desconfie e confirme antes de pagar." Esta correto (nao afirma que e golpe). Manter. Sugestao: nao encurtar para "boleto em nome de terceiro = golpe" na legenda; a legenda diz "boleto em nome de terceiro" sem o "confirme", mas a frase seguinte cobre isso. Aceitavel.
- Ajuste: o gancho "Pare" e imperativo mas nao e urgencia de venda; ok.
- Ver B1, A1, A2.

### l3-03 quanto-cabe: aprovado com ajustes
- Conta confere: 3.000 - 2.200 - 300 = 500. Rotulo ficticio presente na fala e no card 2.
- Ajuste: o rotulo "fictício" aparece so na tela 2 e no card 2; as telas 3 e 4 ("Essenciais: 2.200 · Margem: 300", "Sobra para dividas: 500") ficam sem rotulo. Correcao: manter "Exemplo ficticio" fixo durante toda a conta (o item "Adaptacao" ja prescreve; refletir no texto na tela e nos cards 2 e 3).
- Ajuste: "Se a soma das parcelas passa do que sobra, a proposta nao cabe" esta correto para a soma de todos os acordos (guia, Passo 2). Trecho da fala: "a soma das parcelas da proposta cabe nesses 500 reais?". Correcao: "a soma das parcelas de todas as suas dividas cabe nesses 500 reais?" para nao induzir a usar o teto inteiro em um unico acordo.
- Ajuste: "O simulador faz essa conta sozinho" -> "calcula o valor disponivel a partir dos numeros que voce informa" (precisao; a planilha depende da entrada do usuario).
- Ver B1, A1, A2.

### l3-04 o-que-tem-no-kit: aprovado com ajustes
- "10 modelos" confere com o guia (Modelos 1 a 10). Itens (guia PDF, checklist, simulador .xlsx, bonus) conferem com pagina-vendas.
- Ajuste: o roteiro falado nao cita o bonus "Contas em dia" nem o formato .xlsx, mas legenda e descricao YouTube citam. Aceitavel; opcional: acrescentar "e uma planilha bonus" no trecho 26-36s para consistencia.
- Ajuste: "Quer saber o que tem dentro deste kit antes de comprar? Vou te mostrar." Exige mostrar material real (a adaptacao pede captura). Garantir captura do arquivo real, com exemplos ficticios do guia. Nao usar imagem de terceiros.
- Ajuste: "Detalhes no link na bio" ver A1.
- Ver B1, A2.

### l3-05 por-que-pagar: aprovado com ajustes
- Honesta, nao pressiona. Unica afirmacao factual: "existem modelos gratuitos".
- Ajuste (fonte): "Tem modelo de carta de graca na internet" / "existem modelos gratuitos" e "O que costuma faltar e juntar tudo no mesmo lugar" nao tem fonte registrada (README apenas cita como limitacao). Correcao: registrar em data/ ou no README um exemplo com URL e data de acesso (ex.: pagina de um Procon que ofereca modelo de carta), ou marcar como HIPOTESE/opiniao; na fala, trocar "O que costuma faltar" por "Na minha avaliacao, o que falta..." para tornar explicito que e opiniao.
- Ajuste: "o kit poupa o trabalho de montar tudo do zero" e beneficio de conveniencia, aceitavel; evitar "economiza tempo" com numero.
- Ajuste: CTA "Se a organizacao toda do zero ainda pesa" e ok.
- Ver B1, A1.

### l3-06 pos-acordo-planilha: aprovado com ajustes
- Coerente com guia (Passo 9, Modelos 6 e 10) e com a descricao do bonus. Nao cita prazo da Sumula 548 (bom, nenhum numero).
- Ajuste (clareza/risco): "Acompanhe a baixa: confira se o credor registrou o que foi combinado." "Baixa" e jargao e pode sugerir "nome limpo". Correcao: "Acompanhe se o credor deu baixa na divida em seus sistemas e se a cobranca parou", e na tela/card "Confira se a cobranca acabou". Nao insinuar efeito em score ou cadastro.
- Ajuste: "Se nao aparecer, cobre pelo canal oficial, com o protocolo na mao." ok; opcional acrescentar "e, se precisar, procure o Procon" (guia FAQ).
- Ajuste: mostrar a planilha "Contas em dia" com dados ficticios e rotulo "Exemplo ficticio" na tela.
- Ver B1, A1, A2.

## Fontes verificadas
- workspace/products/kit-negociacao-dividas/guia.md (10 modelos, Passos 2, 7 e 9, FAQ)
- workspace/products/kit-negociacao-dividas/README.md (desatualizado quanto a Google Sheets/.xlsx; ver A3)
- workspace/sales-pages/kit-negociacao-dividas/pagina-vendas.md (preco, .xlsx, bonus, garantia, links)
- Existencia de entrega/*.pdf e entrega/*.xlsx confirmada por listagem de arquivos.
- Nenhuma URL externa foi buscada: as pecas nao fazem afirmacoes factuais externas que dependam de fonte. Regras de plataforma (rotulo de conteudo promocional do TikTok, comportamento de links no YouTube Shorts) nao foram verificadas online e ficam como recomendacao para o usuario confirmar.
