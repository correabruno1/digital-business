item: workspace/sales-pages/kit-negociacao-dividas/ (posicionamento.md, pagina-vendas.md, descricao-curta.md, brief-mensagem.md) vs workspace/products/kit-negociacao-dividas/ (guia.md v0.2, README.md, CHANGELOG.md, entrega/)
parecer: AJUSTES NECESSÁRIOS (nenhum bloqueante de conteúdo proibido; 1 ajuste obrigatório antes de publicar: formato de entrega das planilhas)

# Parte 1 - Página de vendas

## Verificação promessa x produto
| Promessa na página | Existe? |
|---|---|
| 10 modelos de mensagem (WhatsApp, e-mail, roteiro de ligação) | SIM. guia.md tem Modelos 1 a 10; os tipos listados na página batem (1 proposta, 2 detalhamento, 3 contraproposta, 4 ligação, 5 acordo por escrito, 6 quitação, 7 pressão, 8 cobrança duvidosa, 9 corrigir dados, 10 baixa). |
| Checklist antigolpe (sinais, confirmar canais, checagem de boleto, e se já pagou) | SIM (Passo 7). |
| Canais oficiais (genérico), checklist pós-acordo, FAQ | SIM (Passos 8 e 9, seção 12). |
| Simulador: linha por dívida, aba Orçamento, Resumo, Registro | SIM, 5 abas na especificação (Instruções, Orçamento, Simulador, Resumo, Registro). A página descreve 4 e não cita Instruções: não é erro. |
| Bônus "Contas em dia" | SIM (bonus-planilha-contas-em-dia.md, CSV e entrega/Bonus-Contas-em-Dia.xlsx). |
| PDF ~21 páginas | A página NÃO cita número de páginas (ok). PROJECT_STATUS registra 21 p. Não consegui abrir o PDF (sem poppler); contagem não verificada por mim. |
| "duas planilhas no Google Sheets", "link para fazer sua própria cópia", "precisa de conta Google" | NÃO CONFERE com a entrega. Em entrega/ há .xlsx (Simulador-de-Proposta.xlsx, Bonus-Contas-em-Dia.xlsx). Link /copy do Google Sheets só existe como passo pendente do README (itens 6 e 7), sem teste. |
| Bônus "ligada ao simulador" | Parcialmente. É conexão manual (o usuário leva o valor que sobra para a aba Orçamento), não vínculo por fórmula. |

## Promessas proibidas, escassez, depoimentos
- Desconto, prazo, limpar nome, score: a página nega todos explicitamente (intro, FAQ, aviso legal). OK.
- Escassez/urgência/depoimentos/números de venda: nenhum. OK.
- Garantia: só art. 49 CDC, 7 dias. OK.
- Aviso legal presente e coerente com o guia. OK.
- Serasa/Desenrola: a página não os nomeia (coerente com o guia v0.2). Mas veja ajuste 2.
- CONAR/afiliado: não se aplica (produto próprio).

## Ajustes (com correção exata)
1. (OBRIGATÓRIO antes de publicar) Formato das planilhas. Opção A, testar e publicar links /copy do Google Sheets. Opção B, corrigir a página ao que existe hoje:
   - Linha 22: trocar "duas planilhas no Google Sheets" por "duas planilhas (.xlsx) que abrem no Excel, no Google Planilhas ou no LibreOffice".
   - Linhas 39 e 46: remover "(Google Sheets)".
   - Linha 44: trocar por "Você recebe o arquivo .xlsx para baixar e preencher com seus dados."
   - Linha 47: remover "Também com link para fazer sua cópia."
   - Linhas 91 e 92 (FAQ "Preciso de conta Google?"): trocar por "Não é obrigatório. As planilhas abrem em Excel, LibreOffice ou Google Planilhas (gratuito, com conta Google)."
   - posicionamento.md linha 49: acertar a resposta de "Funciona no celular?" (xlsx no celular exige app de planilha; confirmar).
2. Linha 98 (FAQ "O kit indica onde negociar?"): "plataformas oficiais" contradiz o guia v0.2 (Serasa Limpa Nome é privada). Trocar por: "...como começar pelo canal do próprio credor e por plataformas de negociação reconhecidas, e como confirmar...".
3. Linha 47: "ligada ao simulador" trocar por "pensada para alimentar o simulador: o valor que sobra no mês você leva para a aba Orçamento".
4. Linha 5: "sem cair em boleto falso" soa como garantia. Trocar por "para reduzir o risco de cair em boleto falso". (Nome "Sem Golpe" é decisão já tomada; risco baixo, mas manter o aviso legal visível perto do CTA.)
5. Garantia (linha 78): acrescentar "a contar da compra ou do recebimento do produto" no lugar de "contados conforme as regras da plataforma", para não parecer que a plataforma muda o prazo legal.
6. brief-mensagem.md linha 34: texto desatualizado ("os [VERIFICAR FONTE] do guia ainda estão pendentes"). Em v0.2 estão resolvidos; trocar por "fatos do guia conferidos em 2026-12-16 (seção Fontes); só afirmar o que está lá, em linguagem genérica".
7. posicionamento.md linha 52: líquido Kiwify R$ 20,17 e Hotmart R$ 19,94: conferem com os cálculos abaixo; incluir Eduzz (R$ 22,41) e remover o aviso "fontes divergentes" depois da decisão.
8. Pendências esperadas (impedem publicar, não são erro): placeholders {{LINK_CHECKOUT}}, {{EMAIL_SUPORTE}}, {{ANO}}, {{NOME_AUTOR_OU_EMPRESA}}; descricao-curta.md (~440 caracteres) reconferir limite na plataforma escolhida.

# Parte 2 - Taxas para produto de R$ 24,90 (acesso: 2026-12-16)

| Item | Kiwify | Hotmart | Eduzz |
|---|---|---|---|
| Taxa por venda | 8,99% + R$ 2,49 (oficial) | 9,9% + R$ 1,00; a parte fixa passa a R$ 2,49 a partir de 21/09/2026, já em vigor (Central de Ajuda oficial, só o resumo da busca; a página não carregou). Microtransação de 20% só vale até R$ 10, não se aplica | 4,90% + R$ 2,49 por transação; **isenção do 4,9% para produto de até R$ 30 (preço original)**, paga só R$ 2,49 (oficial) |
| Cálculo | 24,90 - 2,24 - 2,49 | 24,90 - 2,47 - 2,49 | 24,90 - 2,49 |
| **Líquido por venda** | **R$ 20,17** | **R$ 19,94** | **R$ 22,41** |
| Prazo (Pix/boleto) | 2 dias (oficial) | DADO INDISPONÍVEL em fonte oficial por tipo; política oficial: saque após 30 dias da aprovação por padrão | até 2 dias úteis após compensação (oficial) |
| Prazo (cartão) | 15 dias (oficial) | 30 dias por padrão (oficial) | 30 dias por padrão (oficial) |
| Taxa de saque | R$ 3,67 por saque (fonte secundária). Oficial: saque automático do cartão via Pix sem taxa | Existe, valor DADO INDISPONÍVEL oficial (secundária: R$ 1,99) | R$ 9,00 por solicitação (Central de Ajuda oficial; snippet de outra página cita R$ 1,99, conflito, conferir no painel) |
| CPF/CNPJ | CPF ou CNPJ; conta bancária no mesmo titular. Conta CNPJ exige conta bancária PJ (conta pessoal falha mesmo para MEI); CPF para CNPJ é irreversível (oficial) | Exige identificação fiscal válida; CPF/CNPJ por nome não citado (oficial) | DADO INDISPONÍVEL em fonte oficial consultada |
| Recebe por Pix | Sim, saque via Pix (oficial) | DADO INDISPONÍVEL (política oficial não cita Pix para saque) | Oficial descreve "transferência bancária"; Pix não confirmado |

Fontes (acessadas em 2026-12-16):
- Kiwify (oficial): https://kiwify.com.br ; https://ajuda.kiwify.com.br/pt-br/category/financeiro-1b6x8q6/ ; https://ajuda.kiwify.com.br/pt-br/article/como-alterar-minha-conta-para-cnpj-1a0i1fp/ ; https://ajuda.kiwify.com.br/pt-br/article/por-que-meu-saque-falhou-gfm3er/ (conteúdo dos artigos via resumo de busca, não abri cada um)
- Kiwify taxa de saque R$ 3,67: fonte secundária (tactus.com.br/como-sacar-dinheiro-na-kiwify/)
- Hotmart (oficial): https://help.hotmart.com/pt-br/article/208298448/quais-sao-as-taxas-cobradas-pela-hotmart- (corpo não carregou; valores vieram de resumo da busca) ; https://www.hotmart.com/legal/pt-BR/payments-policy (lido: saque após 30 dias, taxa de saque existe sem valor)
- Hotmart 9,9%: fonte secundária (tactus.com.br/taxas-da-hotmart-para-produtor/)
- Eduzz (oficial): https://ajuda.eduzz.com/hc/pt-br/articles/1260807397109-quais-s%C3%A3o-as-taxas-cobradas-pela-eduzz (lido; página mostra 14/12/2026). https://www.eduzz.com/taxas retornou 404 no fetch direto.
- Limite mensal de R$ 1.900 para pessoa física na Eduzz: fonte secundária (blog), NÃO confirmado. Meta é R$ 2.000/mês: conferir antes de escolher.

Observações:
- Taxas fixas e % não são devolvidas em reembolso na Eduzz (oficial) e provavelmente nas demais; no 7 dias de garantia o líquido da venda reembolsada é negativo. Impostos não incluídos.
- Saque fixo pesa mais com poucas vendas: com 10 vendas e um saque, Eduzz = R$ 215,10 (R$ 21,51/venda); Kiwify = R$ 198,03 (R$ 19,80/venda, taxa secundária). Hotmart sem dado oficial de saque.

Recomendação: **Eduzz** para começar, pelo critério menor custo (R$ 2,24 a mais por venda que a Kiwify, R$ 2,47 a mais que a Hotmart) por causa da isenção para produtos até R$ 30. Condições: (1) confirmar no painel a isenção, a taxa de saque (R$ 9,00 vs R$ 1,99), o cadastro com MEI/CPF e saque por Pix; (2) confirmar o limite mensal de PF. Se a Eduzz falhar nesses pontos, a alternativa é a **Kiwify**: documentação oficial mais clara para CPF/CNPJ/Pix, prazo de 2 dias no Pix e 15 no cartão; atenção a MEI (usar conta bancária PJ do MEI se cadastrar como CNPJ; decisão CPF para CNPJ é irreversível). Hotmart é a menos vantajosa para este preço. Cadastro e escolha final são do usuário.
