item: publishing/drafts/2026-12-21-l4-*.md (15 rascunhos) + workspace/scripts/videos-lote4.json
parecer: AJUSTES NECESSÁRIOS
bloqueantes: nenhum (sem escassez/urgência falsa, prova social inventada, promessa de desconto/limpeza de nome/score/acordo, nem dado de mercado sem fonte)

## Verificações gerais
1. Fatos do kit: conferem com guia.md e pagina-vendas.md. 10 modelos (confere), checklist antigolpe com 12 sinais (contados no Passo 7: 12), guia com 9 passos (Passo 1 a 9), simulador com abas Orçamento/Simulador/Resumo/Registro, bônus "Contas em dia" de 1 mês, preço R$ 24,90 pagamento único, garantia legal de 7 dias (art. 49 CDC, "a contar da compra ou do recebimento"). Exemplo R$ 2.000 / R$ 1.450 / R$ 100 / R$ 450 bate com o guia e vem rotulado como fictício. Modelo 1 (citado no 02-tarde) e Modelo 7 (2 dias úteis, no 03-noite) existem no guia. Links Eduzz (TikTok) e Kiwify (YouTube) corretos em todos.
2. Gatilhos proibidos: nenhum. A nota "preço e garantia são os de hoje" do 05-noite está só no cabeçalho, não no falado. A ancoragem "compare com a parcela" (04-noite) é aceitável, pois não promete economia.
3. Avisos: "produto próprio" e "material educativo" estão no cartão final de todos os 15 e na legenda/descrição. "O resultado depende do credor" está só em legenda/descrição, nunca no vídeo (ver ajuste G2).
4. JSON: os 15 ids batem com os rascunhos e os blocos embutidos. Cada vídeo soma 42 s (4+10+12+10+6). O render_cards.py quebra linha sozinho (900 px, título 88 pt), então nenhum texto estoura 1080x1920. Os cartões desalinhados com o roteiro estão listados abaixo.
5. Regras de plataforma: NÃO VERIFICADO com fonte. Não consultei a política de serviços financeiros/conteúdo promocional do TikTok nem a do YouTube. O conteúdo é educativo, sem promessa e sem pedir dado sensível. Antes de publicar, o humano deve confirmar a política vigente e ativar o rótulo de conteúdo comercial/promocional ("sua marca") ao publicar no TikTok.

## Ajustes globais (valem para as 15 peças)
- G1. O falado "link na bio" vai também para o Shorts, que não tem bio com link. Gravar uma variante YouTube ("link na descrição") ou trocar por "link no perfil e na descrição". O CTA do TikTok pode ficar como está.
- G2. Incluir "Resultado depende do credor" no cartão final dos 5 vídeos de oferta (noites). Correção: no cartão 5, sub = "Produto próprio · material educativo · resultado depende do credor". Nas manhãs e tardes basta a legenda.
- G3. O bloco "Texto na tela" dos .md diverge do JSON em todos os rascunhos (textos e ordem diferentes). Tratar o JSON como fonte e sincronizar o .md, ou o revisor humano vai aprovar um texto que não é o renderizado.

## Veredito por peça
| Peça | Veredito | Correção exata |
|---|---|---|
| 01 manhã folha-dividas | AJUSTES | Cartões 2 a 4 estão deslocados um bloco. O cartão 2 (4-14 s) mostra "uma folha" enquanto a voz fala da dor; o cartão 3 (14-26 s) mostra "contato oficial" enquanto a voz dita a folha. Trocar por: c2 title "Evitar a fatura é normal" sub "Você não está sozinho"; c3 title "Uma folha, uma linha por dívida" sub "Credor · valor cobrado hoje · dias de atraso · contato oficial confirmado"; c4 mantém. No c5, tirar "Produto próprio" do título (repetido no sub): title "Kit: link na bio". |
| 01 tarde aba-orcamento | AJUSTES (leve) | Falado 26-36 s: "negocie primeiro as contas essenciais" vira "negocie primeiro as dívidas essenciais" (o guia diz dívidas essenciais). Mesma troca na descrição, se houver. |
| 01 noite uma-folha | AJUSTES | (a) O gancho repete o da manhã do mesmo dia ("Sabe quanto deve..."). Novo gancho falado e no c1: "Proposta sem conta na mão: você aceitaria?". (b) "costuma ser a que não cabe no mês" é generalização sem fonte. Trocar por "pode ser a que não cabe no mês" (falado e c2 sub: "Proposta sem conta pode não caber"). |
| 02 manhã ligacao-cobranca | APROVADO | Só o G1. |
| 02 tarde negociar-sem-dinheiro | APROVADO | Só o G1. A citação do Modelo 1 está resumida; manter "Esse é o Modelo 1 do kit" ou dizer "no estilo do Modelo 1". |
| 02 noite kit-nao-resolve | APROVADO | G1 e G2. Peça mais honesta do lote e boa contra objeção. |
| 03 manhã acordo-nao-cabe | APROVADO | Só o G1. |
| 03 tarde sinais-golpe-12 | AJUSTES | O cartão 2 (4-14 s, dor) mostra "Beneficiário diferente do credor", mas a voz só cita isso em 14-26 s, e o cartão 3 mostra só 1 dos 3 sinais. Trocar: c2 title "Pressa · taxa antecipada · Pix pessoal" sub "Golpe de cobrança costuma vir assim"; c3 title "1 Beneficiário ≠ credor · 2 Taxa para liberar · 3 Pressa hoje" sub "Sinais do checklist do kit"; c4 mantém. |
| 03 noite pressa-golpista | AJUSTES | (a) Gancho "costuma pagar errado" é generalização. Trocar por "Quem paga com pressa pode pagar errado" (falado, c1, título Shorts). (b) Descrição YouTube: "é o que golpistas mais exploram" é superlativo sem fonte. Trocar por "é uma das coisas que golpistas exploram". (c) Português: "Você já recusou uma pressa de pagamento?" vira "Você já pediu tempo antes de pagar? Comente como fez." Aplicar G2. |
| 04 manhã dinheiro-some-mes | AJUSTES | Cartões deslocados: o c2 "Primeiro: o essencial" aparece em 4-14 s, mas a voz só diz isso em 14-26 s. Trocar: c2 title "A dívida come o essencial?" sub "Paga-se a conta que grita mais"; c3 title "Primeiro o essencial, depois a margem" sub "Moradia, comida, água, luz, gás, transporte, remédio"; c4 mantém. |
| 04 tarde planilha-contas-em-dia | AJUSTES | Cartões deslocados um bloco: "Entradas · contas · pago ou pendente" (c2) só é dito em 14-26 s, e "Google Planilhas" (c4) só em 36-42 s. Trocar: c2 title "Bônus: planilha Contas em dia" sub "Um mês, arquivo .xlsx"; c3 title "Entradas · contas · pago ou pendente" sub "Mostra quanto sobra no mês"; c4 title "O que sobra vai para a aba Orçamento" sub "Conta de parcela com número real"; c5 title "Abre grátis no Google Planilhas · link na bio" sub "Produto próprio · material educativo". |
| 04 noite pagamento-unico | APROVADO | G1 e G2. "9 passos" confere com o guia; manter. |
| 05 manhã carta-do-banco | APROVADO | Só o G1. |
| 05 tarde nao-sei-planilha | APROVADO | Só o G1. |
| 05 noite o-que-voce-leva | AJUSTES | O gancho "Se você só pode ver uma coisa, veja o que você leva" é confuso e fraco (c1 "Só pode ver uma coisa? Veja isto" também). Novo gancho falado e c1: "3 arquivos para negociar sem cair em golpe". Isso confere: guia PDF + simulador + bônus. Aplicar G2. Remover do cabeçalho do .md a frase "preço e garantia são os de hoje", para ninguém ler como urgência. |

## Ganchos (item 6)
Fortes e distintos: 02-manhã (cena da ligação), 02-noite ("Esse kit resolve minha dívida?"), 03-tarde ("Um já basta"), 03-manhã, 04-noite (contraste com assinatura). Fracos ou repetidos: 01-noite (repete 01-manhã) e 05-noite (confuso), ambos com troca sugerida acima. Padrão repetido: 12 dos 15 terminam com "Comente" no mesmo molde. Isso é aceitável por ser o gatilho de compromisso, mas variar 2 ou 3 finais (ex.: "Salva este vídeo") reduz a sensação de repetição.

## Fontes verificadas
- workspace/briefs/2026-12-21-lote4-conversao-3x-dia.md
- workspace/sales-pages/kit-negociacao-dividas/pagina-vendas.md
- workspace/products/kit-negociacao-dividas/guia.md (lido por inteiro; contagens conferidas)
- scripts/render_cards.py (quebra de linha e tamanhos)
- Não consultado: políticas externas de TikTok e YouTube (sem URL verificada, ver item 5).
