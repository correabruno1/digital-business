# Especificação: planilha "Simulador de proposta" (Google Sheets)

Objetivo: o comprador registra suas dívidas, calcula quanto cabe por mês e compara propostas recebidas. A planilha só compara números; não avalia aspectos jurídicos.

Configurações gerais
- Idioma/local da planilha: Português (Brasil) (Arquivo > Configurações > Local = Brasil). As fórmulas abaixo estão em português, com ponto e vírgula como separador.
- Formato de moeda: R$ #.##0,00. Dados de exemplo ficam em **fundo cinza claro** e na aba existe o aviso "EXEMPLO FICTÍCIO – apague antes de usar".
- Cores: cabeçalho azul escuro com texto branco; células de preenchimento do usuário em amarelo claro; células calculadas em branco (protegidas).
- Congelar linha 1 nas abas com tabela.
- Proteção: proteger as colunas calculadas (A, J, K, L, N) e as células do Resumo, com aviso "só edite as células amarelas" (Dados > Proteger planilhas e intervalos > Mostrar aviso ao editar).

Abas (nesta ordem): Instruções, Orçamento, Simulador, Resumo, Registro.

---

## Aba 1 – Instruções

| Célula | Conteúdo |
|---|---|
| A1 | Simulador de proposta – como usar |
| A3 | 1. Preencha a aba Orçamento (células amarelas). |
| A4 | 2. Liste cada dívida na aba Simulador (uma por linha, até 20). |
| A5 | 3. Quando receber uma proposta, preencha parcelas e valor da parcela. |
| A6 | 4. Veja a aba Resumo: a soma das parcelas cabe no valor disponível? |
| A7 | 5. Registre protocolos e combinados na aba Registro. |
| A9 | Os números de exemplo são fictícios. Apague-os (selecione as células cinza e pressione Delete) antes de usar. |
| A10 | Esta planilha é um instrumento de organização. Não é consultoria jurídica ou financeira e não garante desconto, aprovação ou prazo. |
| A11 | Faça uma cópia antes de editar: Arquivo > Fazer uma cópia. |

---

## Aba 2 – Orçamento

| Célula | Rótulo / conteúdo | Tipo |
|---|---|---|
| A1 | Orçamento mensal | título |
| A2 | Entradas do mês | rótulo |
| B2 | valor (R$) | entrada do usuário |
| A3 | Essenciais (moradia, comida, água, luz, gás, transporte, saúde) | rótulo |
| B3 | valor (R$) | entrada do usuário |
| A4 | Margem para imprevistos | rótulo |
| B4 | valor (R$) | entrada do usuário |
| A5 | Outras despesas fixas que você não pode cortar este mês | rótulo |
| B5 | valor (R$) | entrada do usuário |
| A6 | **Disponível para dívidas por mês** | rótulo |
| B6 | `=MÁXIMO(0; B2-B3-B4-B5)` | calculado |
| A7 | Aviso | rótulo |
| B7 | `=SE(B2-B3-B4-B5<0; "Atenção: seu orçamento está negativo antes das dívidas. Veja o guia (Passo 2) e procure orientação."; "")` | calculado |

Validações
- B2:B5: Dados > Validação de dados > Número > maior ou igual a 0; mensagem "Digite um valor em reais, sem texto".
- B2: não vazio (critério personalizado `=NÃO(ÉCÉL.VAZIA(B2))` opcional).

---

## Aba 3 – Simulador (aba principal)

Linha 1 = cabeçalho. Linhas 2 a 21 = dívidas (20 linhas).

| Col. | Cabeçalho | Tipo | Fórmula / regra |
|---|---|---|---|
| A | Nº | calculado | A2: `=SE(B2="";"";LIN()-1)` (arraste até A21) |
| B | Credor (descrição genérica) | texto | Ex.: "A loja", "Seu banco". Não coloque dados sensíveis. |
| C | Prioridade | lista suspensa | Valores: `1 - Essencial`, `2 - Importante`, `3 - Demais` |
| D | Valor da dívida (R$) | número | Use o **valor cobrado hoje** (confirmado no canal oficial), o mesmo da coluna "Cobrado hoje" do Passo 1 do guia. Validação: número >= 0 |
| E | Dias de atraso | número | Validação: número inteiro >= 0 |
| F | Contato oficial confirmado | texto | Telefone/app/site que você confirmou |
| G | Canal confirmado como oficial? | lista suspensa | `Sim`, `Não` |
| H | Nº de parcelas propostas | número | Validação: número inteiro >= 1 |
| I | Valor da parcela proposta (R$) | número | Validação: número > 0 |
| J | Total a pagar (R$) | calculado | `=SE(E(H2<>"";I2<>"");H2*I2;"")` |
| K | Diferença vs. valor da dívida (R$) | calculado | `=SE(OU(J2="";D2="");"";J2-D2)` |
| L | % da folga mensal usada | calculado | `=SE(OU(I2="";Orçamento!$B$6=0);"";I2/Orçamento!$B$6)` (formato porcentagem, 1 casa) |
| M | Status | lista suspensa | `Sem contato`, `Proposta pedida`, `Proposta recebida`, `Contraproposta enviada`, `Acordo por escrito recebido`, `Acordo fechado`, `Pago`, `Baixa confirmada` |
| N | Alerta antigolpe | calculado | `=SE(B2="";"";SE(G2="Não";"Confirme o canal antes de pagar";SE(G2="";"Marque se o canal é oficial";"")))` |
| O | Observações | texto | Livre |

Formatação condicional
- Coluna N: se não vazia (`=$N2<>""`), fundo vermelho claro.
- Coluna K: maior que 0 = texto laranja (paga mais que o valor registrado); menor que 0 = texto verde.
- Coluna M = "Pago" ou "Baixa confirmada": linha com fundo verde claro (fórmula personalizada `=OU($M2="Pago";$M2="Baixa confirmada")`).
- Linha de totais (linha 23): ver abaixo.

Linha de totais (linha 23, fora do intervalo de dados)
- A23: `TOTAIS`
- D23: `=SOMA(D2:D21)`
- I23: `=SOMA(I2:I21)` (soma das parcelas mensais)
- J23: `=SOMA(J2:J21)`
- K23: `=SOMA(K2:K21)`
- L23: `=SE(Orçamento!$B$6=0;"";I23/Orçamento!$B$6)`

Ordenação sugerida: filtro (Dados > Criar um filtro) em todas as colunas, para ordenar por Prioridade (C).

### Exemplo preenchido (valores FICTÍCIOS)

Premissas do exemplo na aba Orçamento: entradas R$ 2.000,00; essenciais R$ 1.450,00; margem R$ 100,00; outras fixas R$ 0,00. Resultado: B6 = R$ 450,00.

| Nº | Credor | Prioridade | Valor da dívida | Atraso (dias) | Contato oficial | Canal oficial? | Parcelas | Parcela | Total | Diferença | % da folga | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A companhia de energia | 1 - Essencial | 295,00 | 45 | Canal do verso da conta | Sim | 4 | 70,00 | 280,00 | -15,00 | 15,6% | Acordo fechado |
| 2 | Seu banco (cartão) | 2 - Importante | 1.700,00 | 200 | App do banco | Sim | 12 | 120,00 | 1.440,00 | -260,00 | 26,7% | Proposta recebida |
| 3 | A loja de roupas | 3 - Demais | 780,00 | 120 | App da loja | Sim | 6 | 80,00 | 480,00 | -300,00 | 17,8% | Contraproposta enviada |
| 4 | A operadora de internet | 3 - Demais | 150,00 | 60 | Central do verso da fatura | Sim | 3 | 50,00 | 150,00 | 0,00 | 11,1% | Proposta recebida |
| 5 | Mensalidade da academia | 3 - Demais | 240,00 | 90 | Recepção/site oficial | Sim | 4 | 60,00 | 240,00 | 0,00 | 13,3% | Proposta pedida |

Totais do exemplo: dívidas (valor cobrado hoje) R$ 3.165,00; soma das parcelas R$ 380,00; total a pagar R$ 2.590,00; diferença -R$ 575,00; folga usada 84,4%. As dívidas 1 a 3 usam os mesmos valores "cobrado hoje" do exemplo do guia (R$ 295,00, R$ 1.700,00 e R$ 780,00).

Observação para o comprador: o exemplo existe só para mostrar a conta. Não representa o que o credor vai oferecer, e as diferenças positivas ou negativas não são previsão de nada.

---

## Aba 4 – Resumo

| Célula | Rótulo | Fórmula |
|---|---|---|
| A1 | Resumo | título |
| A2 | Disponível para dívidas por mês | B2: `=Orçamento!B6` |
| A3 | Soma das parcelas propostas | B3: `=Simulador!I23` |
| A4 | Folga mensal (disponível menos parcelas) | B4: `=B2-B3` |
| A5 | Situação | B5: `=SE(B3=0;"Nenhuma proposta registrada";SE(B3<=B2;"Cabe no orçamento";"Não cabe: contraproponha ou ajuste prazos"))` |
| A6 | Total das dívidas registradas | B6: `=Simulador!D23` |
| A7 | Total a pagar nas propostas | B7: `=Simulador!J23` |
| A8 | Diferença total vs. dívidas | B8: `=Simulador!K23` |
| A9 | Dívidas essenciais (prioridade 1) | B9: `=CONT.SE(Simulador!C2:C21;"1 - Essencial")` |
| A10 | Dívidas com canal não confirmado | B10: `=CONT.SE(Simulador!G2:G21;"Não")` |
| A11 | Dívidas pagas | B11: `=CONT.SE(Simulador!M2:M21;"Pago")+CONT.SE(Simulador!M2:M21;"Baixa confirmada")` |
| A12 | Parcelas essenciais (soma) | B12: `=SOMASE(Simulador!C2:C21;"1 - Essencial";Simulador!I2:I21)` |
| A13 | Aviso | B13: `=SE(B10>0;"Há dívida com canal não confirmado. Confirme pelo site/app oficial antes de pagar.";"")` |

Formatação condicional: B5 verde se "Cabe no orçamento"; vermelho se começa com "Não cabe".

Exemplo (FICTÍCIO): B2 = 450,00; B3 = 380,00; B4 = 70,00; B5 = "Cabe no orçamento"; B6 = 3.165,00; B7 = 2.590,00; B8 = -575,00; B9 = 1; B10 = 0; B11 = 0; B12 = 70,00.

---

## Aba 5 – Registro

Linha 1 = cabeçalho; linhas 2 a 200 para registros.

| Col. | Cabeçalho | Tipo | Regra |
|---|---|---|---|
| A | Data | data | Validação: data; formato dd/mm/aaaa |
| B | Credor | lista suspensa | Intervalo de origem: `=Simulador!B2:B21` |
| C | Canal usado | lista suspensa | `App/site oficial`, `Chat oficial`, `Telefone oficial`, `E-mail oficial`, `Presencial`, `Outro` |
| D | Protocolo | texto | |
| E | Atendente | texto | |
| F | O que foi combinado | texto | |
| G | Proposta recebida por escrito? | lista suspensa | `Sim`, `Não` |
| H | Próxima ação | texto | |
| I | Prazo da próxima ação | data | |
| J | Parcela nº | número | Opcional |
| K | Vencimento da parcela | data | Opcional |
| L | Paga? | lista suspensa | `Sim`, `Não` |
| M | Aviso | calculado | `=SE(E(F2<>"";G2="Não");"Peça por escrito antes de pagar";"")` |

Exemplo (FICTÍCIO):

| Data | Credor | Canal | Protocolo | Atendente | Combinado | Por escrito? | Próxima ação | Prazo |
|---|---|---|---|---|---|---|---|---|
| 01/01/2027 | A companhia de energia | App/site oficial | EXEMPLO-0001 | Não informado | 4 parcelas de R$ 70,00, vencimento dia 10 | Sim | Pagar parcela 1 | 10/01/2027 |
| 03/01/2027 | A loja de roupas | Chat oficial | EXEMPLO-0002 | Não informado | Contraproposta de 6 parcelas de R$ 80,00 | Não | Aguardar resposta por escrito | 08/01/2027 |

---

## Entrega ao comprador

Publicar a planilha como modelo: o usuário (autor) cria a planilha no Google Sheets, compartilha com "qualquer pessoa com o link" como **Leitor**, e envia ao comprador o link com `/copy` no final no lugar de `/edit` (ex.: `.../d/ID_DA_PLANILHA/copy`), para que o Google peça para "Fazer uma cópia". Instruções completas no README.

## Importação do CSV

O arquivo `planilha-simulador.csv` traz os dados da aba Simulador com os valores de exemplo (sem fórmulas). Depois de importar, o autor cola as fórmulas das colunas A, J, K, L, N conforme a tabela acima, cria as demais abas, validações e formatações.
