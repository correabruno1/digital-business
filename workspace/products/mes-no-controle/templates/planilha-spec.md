# Especificação da planilha "Mês no Controle" (v0.1.0)

Documento para montar o arquivo `.xlsx` (Excel) compatível com Google Planilhas. **Nenhuma fórmula foi executada ainda**: ao montar, teste com os dados da seção "Resultados esperados do exemplo" no fim deste arquivo.

## 0. Regras gerais

- **Notação das fórmulas:** inglês, separador de argumentos **vírgula** (`,`), que é como o arquivo `.xlsx` as armazena e como Google Planilhas em inglês aceita. Em Excel em português do Brasil, digite com `;` como separador e os nomes em português (tabela abaixo). Dica: se o arquivo for gerado por script (por exemplo, openpyxl), grave em inglês; o Excel em português converte na abertura.
- **Sem macros, sem VBA, sem funções novas** (nada de XLOOKUP, LET, FILTER, LAMBDA). Funções usadas: SUM, SUMIF, COUNT, COUNTA, COUNTIF, COUNTIFS, IF, AND, OR, IFERROR, INDEX, MATCH, VLOOKUP, MAX, MIN, ROUNDUP, ISNUMBER.
- **Tabela de tradução (Excel pt-BR):** SUM=SOMA, SUMIF=SOMASE, COUNT=CONT.NÚM, COUNTA=CONT.VALORES, COUNTIF=CONT.SE, COUNTIFS=CONT.SES, IF=SE, AND=E, OR=OU, IFERROR=SEERRO, INDEX=ÍNDICE, MATCH=CORRESP, VLOOKUP=PROCV, MAX=MÁXIMO, MIN=MÍNIMO, ROUNDUP=ARREDONDAR.PARA.CIMA, ISNUMBER=ÉNÚM.
- **Nomes das abas** (até 25 caracteres; as fórmulas abaixo usam estes nomes exatos, entre aspas simples): `Comece Aqui` (11), `Gastos 7 Dias` (13), `Orçamento do Mês` (16), `Contas Atrasadas` (16), `Perguntas ao Credor` (19), `Metas e Reserva` (15), `Resumo` (6), `Exemplo Preenchido` (18), `Listas` (6).
- **Ordem das abas:** Comece Aqui, Gastos 7 Dias, Orçamento do Mês, Contas Atrasadas, Perguntas ao Credor, Metas e Reserva, Resumo, Exemplo Preenchido, Listas.
- **Convenção de cores:** células de **entrada** (o usuário preenche) em fundo amarelo claro `#FFF9DB`; células de **fórmula** em fundo cinza claro `#F1F3F5` e **protegidas** (bloquear apenas essas, sem senha, para o usuário poder desbloquear); cabeçalhos em azul-escuro `#1F3A5F` com texto branco e negrito; títulos de seção em negrito, fonte 12.
- **Formatos:** valores em moeda `R$ #.##0,00` (no Excel pt-BR; no formato americano, `"R$" #,##0.00`); percentuais `0%` ou `0,0%`; datas `dd/mm/aaaa`.
- **Fonte:** Calibri 11 (ou Arial 10). Congelar painéis na linha de cabeçalho de cada tabela. Largura de colunas: ajustar ao conteúdo (descrição ≥ 30, valores ≥ 14).
- **Orientação de impressão:** paisagem para `Contas Atrasadas` e `Perguntas ao Credor`; retrato para as demais.
- **Compatibilidade:** listas suspensas apontam para intervalos na aba `Listas` (Excel 2010+ e Google Planilhas aceitam referência a outra aba na validação).
- **Linhas de exemplo:** os dados de exemplo ficam apenas na aba `Exemplo Preenchido`. As abas de uso entregam-se **vazias** (só com os rótulos e fórmulas).

---

## 1. Aba `Listas` (auxiliar; pode ficar visível com aviso "não altere", ou oculta)

Finalidade: fontes das listas suspensas.

| Coluna | Cabeçalho (linha 1) | Conteúdo (linhas 2 em diante) |
|---|---|---|
| A | Classificação | A2 Essencial · A3 Ajustável · A4 Escolha |
| B | Forma de pagamento | B2 Dinheiro · B3 Débito · B4 Pix · B5 Crédito · B6 Outro |
| C | Bloco | C2 Fixo · C3 Variável |
| D | Status da negociação | D2 Ainda não contatei · D3 Pedi informações · D4 Proposta recebida · D5 Aguardando 48h · D6 Acordo fechado · D7 Acordo quitado · D8 Contestada/em análise |
| E | Tipo de dívida | E2 Moradia · E3 Energia/Água/Gás · E4 Alimentação · E5 Saúde · E6 Transporte para o trabalho · E7 Cartão de crédito · E8 Empréstimo · E9 Loja/Crediário · E10 Telefone/Internet · E11 Outro |
| F | Prioridade sugerida | F2 a F6 = 1 · F7 a F10 = 2 · F11 = 3 (alinhada a E2:E11) |
| G | Resposta | G2 Sim · G3 Não · G4 Aguardando |
| H | Prioridade | H2 1 · H3 2 · H4 3 |

Os itens da coluna D devem ser **idênticos** aos textos usados nas fórmulas (`Acordo fechado`, `Acordo quitado`, `Ainda não contatei`).

---

## 2. Aba `Comece Aqui` (instruções)

**Finalidade:** orientar o uso. Sem fórmulas, exceto o campo de nome.

Layout (coluna A larga, ~110 caracteres, texto quebrado):

- A1 (título, fonte 18): `Mês no Controle`
- A2: `Nome (opcional):` · B2 entrada (texto)
- A4 (negrito): `Como usar em 7 passos`
- A5 a A11 (um passo por linha):
  1. `Gastos 7 Dias: anote tudo o que sair do seu bolso por 7 dias (Módulo 1).`
  2. `Classifique cada gasto em Essencial, Ajustável ou Escolha (Módulo 2).`
  3. `Orçamento do Mês: preencha entradas e gastos, previsto e realizado (Módulo 3).`
  4. `Contas Atrasadas: liste cada dívida e veja a ordem sugerida (Módulo 4).`
  5. `Perguntas ao Credor: use o checklist antes de aceitar qualquer proposta; espere 48h (Módulo 5).`
  6. `Metas e Reserva: comece a reserva pelo Degrau 1 (Módulo 6).`
  7. `Resumo: leia o painel e faça a virada de mês (Módulo 7).`
- A13 (negrito): `Legenda de cores`; A14 (célula amarela): `Amarelo = você preenche`; A15 (célula cinza): `Cinza = calculado pela planilha, não digite aqui`.
- A17 (negrito): `Avisos`
- A18: `Este material é educativo e de organização pessoal. Não é consultoria financeira, jurídica ou contábil, nem recomendação de investimento, crédito ou produto financeiro. Não promete resultado nem prazo.`
- A19: `A aba "Exemplo Preenchido" mostra dados fictícios para você ver como fica. Não apague: use-a como referência.`
- A21 (negrito): `Como começar um novo mês`
- A22: `Opção simples: salve uma cópia do arquivo com o nome do mês e limpe as colunas amarelas de Orçamento do Mês e Gastos 7 Dias. As abas Contas Atrasadas, Perguntas ao Credor e Metas e Reserva continuam de um mês para o outro.`
- A24 (negrito): `Minha frase de descoberta (Módulo 1)`; A25 (amarela, 3 linhas altas): entrada de texto livre.

---

## 3. Aba `Gastos 7 Dias`

**Finalidade:** registrar 7 dias de gastos, classificar e ver totais.

**Cabeçalho da aba**
- A1: `Gastos de 7 dias` (título)
- A2: `Primeiro dia do registro:` · B2 entrada (data, formato dd/mm/aaaa)

**Tabela principal** (cabeçalho na linha 4; dados nas linhas **5 a 104**, 100 linhas)

| Col | Cabeçalho | Tipo | Exemplo | Validação / formato |
|---|---|---|---|---|
| A | Data | data | 01/03/2027 | Validação de data (qualquer data); formato dd/mm |
| B | Descrição | texto | Pão e leite | Livre |
| C | Valor (R$) | moeda | 18,50 | Número decimal ≥ 0 (rejeitar texto e negativos) |
| D | Classificação | lista | Essencial | Lista: `=Listas!$A$2:$A$4` |
| E | Forma de pagamento | lista | Dinheiro | Lista: `=Listas!$B$2:$B$6` |
| F | Observação | texto | estimado | Livre |

**Painel de totais** (cabeçalho em H4:J4: `Classificação`, `Total (R$)`, `% do total`)

| Célula | Conteúdo |
|---|---|
| H5 · H6 · H7 | `Essencial` · `Ajustável` · `Escolha` (texto fixo) |
| I5 (copiar até I7) | `=SUMIF($D$5:$D$104,H5,$C$5:$C$104)` |
| J5 (copiar até J7) | `=IF($I$8=0,0,I5/$I$8)` (formato 0,0%) |
| H8 | `Total` |
| I8 | `=SUM($C$5:$C$104)` |
| J8 | `=SUM(J5:J7)` |
| H9 · I9 | `Sem classificação` · `=I8-SUM(I5:I7)` |
| H10 · I10 | `Média por dia` · `=I8/7` |
| H11 · I11 | `Maior gasto (R$)` · `=MAX($C$5:$C$104)` |
| H12 · I12 | `Nº de lançamentos` · `=COUNT($C$5:$C$104)` |

**Totais por dia** (cabeçalho em L4:M4: `Dia`, `Total do dia`; linhas 5 a 11)

| Célula | Fórmula |
|---|---|
| L5 | `=IF($B$2="","",$B$2)` |
| L6 | `=IF($B$2="","",$B$2+1)` (L7: `+2`, L8: `+3`, L9: `+4`, L10: `+5`, L11: `+6`) |
| M5 (copiar até M11) | `=IF(L5="","",SUMIF($A$5:$A$104,L5,$C$5:$C$104))` |

**Formatação condicional**
1. `A5:F104`, fórmula `=AND($C5<>"",$D5="")` → fundo amarelo `#FFE066` (gasto sem classificação).
2. `D5:D104`: igual a `Essencial` → fundo verde claro `#D3F9D8`; `Ajustável` → laranja claro `#FFE8CC`; `Escolha` → azul claro `#D0EBFF`.
3. `M5:M11`, fórmula `=AND(ISNUMBER($M5),$I$10>0,$M5>1.5*$I$10)` → texto vermelho negrito (dia bem acima da média; é só destaque informativo).
4. `I9`: valor maior que 0 → fundo amarelo `#FFE066`.

**Células de entrada (amarelo):** B2, A5:F104. **Fórmulas (cinza):** H5:J12, L5:M11.

---

## 4. Aba `Orçamento do Mês`

**Finalidade:** orçamento com três colunas (previsto, realizado, diferença), entradas, fixos e variáveis, categorizado em essencial/ajustável/escolha.

**Cabeçalho**
- A1: `Orçamento do mês`
- A2: `Mês de referência:` · B2 entrada (texto livre, ex.: `Março/2027`)

**Entradas** (A4: `ENTRADAS`; cabeçalho na linha 5: A `Fonte`, B `Previsto (R$)`, C `Realizado (R$)`; linhas 6 a 10 de entrada)
- Linha 11: A11 `Total de entradas` · B11 `=SUM(B6:B10)` · C11 `=SUM(C6:C10)`.
- Sugestão de rótulos pré-escritos em A6:A8 (editáveis): `Salário líquido`, `Renda extra / bicos`, `Benefícios`. A9:A10 vazias.
- Validação B6:C10: número decimal ≥ 0.

**Gastos** (A14: `GASTOS`; cabeçalho na linha 15; dados nas linhas **16 a 55**, 40 linhas)

| Col | Cabeçalho | Tipo | Exemplo | Validação / fórmula |
|---|---|---|---|---|
| A | Item | texto | Aluguel | Livre |
| B | Bloco | lista | Fixo | `=Listas!$C$2:$C$3` |
| C | Categoria | lista | Essencial | `=Listas!$A$2:$A$4` |
| D | Previsto (R$) | moeda | 650,00 | Número decimal ≥ 0 |
| E | Realizado (R$) | moeda | 650,00 | Número decimal ≥ 0 |
| F | Diferença (R$) | moeda | 0,00 | `=IF(OR(D16="",E16=""),"",D16-E16)` (positivo = sobrou) |
| G | Status | texto | Dentro do previsto | `=IF(D16="","",IF(E16="","Pendente",IF(E16>D16,"Acima do previsto","Dentro do previsto")))` |

**Linha 16 especial (automática):**
- A16: `Parcelas de acordos (vem de Contas Atrasadas)` (texto fixo)
- B16: `Fixo` · C16: `Essencial` (texto fixo, protegidos)
- D16: `=SUMIF('Contas Atrasadas'!$L$5:$L$34,"Acordo fechado",'Contas Atrasadas'!$P$5:$P$34)`
- E16: entrada manual (o usuário digita o que de fato pagou das parcelas)
- F16 e G16: mesmas fórmulas das demais linhas.
- Linhas **17 a 55**: livres. Sugestão de itens pré-escritos em A17:A30 (editáveis, sem valores, com B e C pré-preenchidos):

| Linha | Item | Bloco | Categoria |
|---|---|---|---|
| 17 | Aluguel / moradia | Fixo | Essencial |
| 18 | Energia | Variável | Essencial |
| 19 | Água | Variável | Essencial |
| 20 | Gás | Variável | Essencial |
| 21 | Internet e celular | Fixo | Essencial |
| 22 | Mercado | Variável | Essencial |
| 23 | Transporte | Variável | Essencial |
| 24 | Remédios e saúde | Variável | Essencial |
| 25 | Lanches e almoço fora | Variável | Ajustável |
| 26 | Roupas e calçados | Variável | Ajustável |
| 27 | Delivery | Variável | Escolha |
| 28 | Assinaturas (streaming etc.) | Fixo | Escolha |
| 29 | Lazer e saídas | Variável | Escolha |
| 30 | Imprevistos | Variável | Essencial |

- Linha 56 (totais): A56 `Total de gastos` · D56 `=SUM(D16:D55)` · E56 `=SUM(E16:E55)` · F56 `=D56-E56`.

**Painel lateral 1 — por categoria** (I14: `POR CATEGORIA`; cabeçalho I15:L15: `Categoria`, `Previsto`, `Realizado`, `% da renda (realizado)`)

| Célula | Conteúdo |
|---|---|
| I16 · I17 · I18 | `Essencial` · `Ajustável` · `Escolha` |
| J16 (até J18) | `=SUMIF($C$16:$C$55,$I16,$D$16:$D$55)` |
| K16 (até K18) | `=SUMIF($C$16:$C$55,$I16,$E$16:$E$55)` |
| L16 (até L18) | `=IF($C$11=0,0,K16/$C$11)` |
| I19 · J19 · K19 · L19 | `Total` · `=SUM(J16:J18)` · `=SUM(K16:K18)` · `=IF($C$11=0,0,K19/$C$11)` |
| I20 · J20 · K20 | `Sem categoria` · `=D56-J19` · `=E56-K19` |

**Painel lateral 2 — por bloco** (I22:K22: `Bloco`, `Previsto`, `Realizado`)
- I23 `Fixo`, I24 `Variável`; J23 `=SUMIF($B$16:$B$55,$I23,$D$16:$D$55)`; K23 `=SUMIF($B$16:$B$55,$I23,$E$16:$E$55)` (copiar para a linha 24).
- I25 `Total` · J25 `=SUM(J23:J24)` · K25 `=SUM(K23:K24)`.

**Saldo**
- I28: `Saldo previsto (entradas − gastos)` · J28 `=B11-D56`
- I29: `Saldo realizado (entradas − gastos)` · J29 `=C11-E56`

**Formatação condicional**
1. `J28:J29`: menor que 0 → fundo vermelho claro `#FFC9C9` e texto vermelho escuro; maior ou igual a 0 → fundo verde claro `#D3F9D8`.
2. `G16:G55`: igual a `Acima do previsto` → texto vermelho; `Pendente` → texto cinza; `Dentro do previsto` → texto verde.
3. `F16:F55`: menor que 0 → texto vermelho.
4. `J20:K20`: diferente de 0 → fundo amarelo `#FFE066` (há linhas sem categoria ou sem bloco).
5. `C16:C55`, fórmula `=AND($D16<>"",$C16="")` → fundo amarelo `#FFE066`.

**Células de entrada:** B2, A6:C10 (exceto A11:C11), A17:E55, E16. **Fórmulas:** F16:G55, B11:C11, D16, D56:F56, I16:L20, I23:K25, J28:J29.

---

## 5. Aba `Contas Atrasadas`

**Finalidade:** lista de dívidas com prioridade e status da negociação.

**Faixa superior (linha 2, fórmulas)**
- A2: `Dívidas listadas:` · B2 `=COUNTA(B5:B34)`
- D2: `Total atual cobrado (sem quitadas):` · E2 `=SUMIF(L5:L34,"<>Acordo quitado",E5:E34)`
- G2: `Parcelas mensais de acordos fechados:` · J2 `=SUMIF(L5:L34,"Acordo fechado",P5:P34)`

**Tabela** (cabeçalho na linha 4; dados nas linhas **5 a 34**, 30 dívidas)

| Col | Cabeçalho | Tipo | Exemplo | Validação / fórmula |
|---|---|---|---|---|
| A | Nº | número | 1 | `=IF(B5="","",ROW()-4)` (fórmula; `ROW` existe no Excel e Sheets) |
| B | Credor | texto | Companhia de energia | Livre |
| C | Tipo de dívida | lista | Energia/Água/Gás | `=Listas!$E$2:$E$11` |
| D | Valor original (R$) | moeda | 210,00 | Decimal ≥ 0 |
| E | Valor atual cobrado (R$) | moeda | 236,50 | Decimal ≥ 0 |
| F | Diferença (R$) | moeda | 26,50 | `=IF(OR(D5="",E5=""),"",E5-D5)` |
| G | Vencimento original | data | 10/09/2026 | Data |
| H | Prioridade sugerida | número | 1 | `=IF(C5="","",IFERROR(VLOOKUP(C5,Listas!$E$2:$F$11,2,FALSE),""))` |
| I | Prioridade final (opcional) | lista | (vazio) | `=Listas!$H$2:$H$4` |
| J | Prioridade usada | número | 1 | `=IF(B5="","",IF(I5<>"",I5,H5))` |
| K | Ordem | número | 1 | `=IF(OR(B5="",J5=""),"",COUNTIF($J$5:$J$34,"<"&J5)+COUNTIFS($J$5:J5,J5))` |
| L | Status da negociação | lista | Proposta recebida | `=Listas!$D$2:$D$8` |
| M | Último contato | data | 12/12/2026 | Data |
| N | Próximo passo | texto | Aguardar 48h e confirmar no app | Livre |
| O | Valor do acordo (R$) | moeda | 900,00 | Decimal ≥ 0 |
| P | Parcela mensal do acordo (R$) | moeda | 150,00 | Decimal ≥ 0 |

Lógica da ordem: menor prioridade (1) primeiro; dentro do mesmo nível, ordem da lista. Se `B` estiver vazio, `A`, `J` e `K` mostram vazio.

**Observação visível na aba** (linha 36, texto em itálico): `A prioridade sugerida é uma orientação geral por tipo de dívida, não uma regra nem orientação jurídica. Em dúvida, procure o Procon, a Defensoria Pública ou um profissional.`

**Formatação condicional**
1. `A5:P34`, fórmula `=$J5=1` → borda esquerda vermelha e fundo `#FFF5F5`; `=$J5=2` → fundo `#FFF9DB`; `=$J5=3` → fundo `#F1F3F5`.
2. `L5:L34`: `Acordo quitado` → texto verde negrito; `Acordo fechado` → texto verde; `Ainda não contatei` → texto vermelho; `Contestada/em análise` → texto roxo.
3. `M5:M34`, fórmula `=AND($M5<>"",$L5<>"Acordo quitado",TODAY()-$M5>30)` → fundo laranja claro (contato antigo; `TODAY` funciona em ambos).
4. `F5:F34`: maior que 0 → texto vermelho.

**Células de entrada:** B5:E34, G5:G34, I5:I34, L5:P34. **Fórmulas:** A5:A34, F5:F34, H5:H34, J5:K34, B2, E2, J2.

---

## 6. Aba `Perguntas ao Credor`

**Finalidade:** checklist de 16 perguntas por dívida (até 5 dívidas, na ordem de prioridade).

**Cabeçalho**
- A1: `Perguntas ao credor — antes de aceitar qualquer proposta`
- A2: `Regra das 48h: depois de receber uma proposta, espere 48 horas antes de aceitar.`

**Linha 3 (números, fórmulas fixas):** E3 `1`, F3 `2`, G3 `3`, H3 `4`, I3 `5` (rótulo D3: `Posição na ordem →`).
**Linha 4 (cabeçalho dinâmico):** A4 `Nº` · B4 `Pergunta` · C4 `Obrigatória antes de aceitar?` · D4 `Por que perguntar` · E4 até I4:
`=IFERROR(INDEX('Contas Atrasadas'!$B$5:$B$34,MATCH(E$3,'Contas Atrasadas'!$K$5:$K$34,0)),"(sem dívida)")` (copiar de E4 até I4).

**Linhas 5 a 20 (16 perguntas)** com colunas A (Nº), B (pergunta), C (`Sim`/`Não`), D (motivo curto). Colunas E:I = entrada com lista `=Listas!$G$2:$G$4` (Sim, Não, Aguardando).

| Nº | Pergunta | Obrig. | Por que perguntar |
|---|---|---|---|
| 1 | Qual é o valor original e o atual? Como foi calculado (juros, multa, encargos)? | Sim | Entender de onde vem o valor |
| 2 | Existe desconto para pagamento à vista? Até quando vale? | Sim | Comparar opções |
| 3 | Se parcelar, qual é o valor total no fim e quanto é juro? | Sim | Custo total |
| 4 | Há taxas extras, tarifas ou seguros incluídos? | Sim | Evitar custos escondidos |
| 5 | Posso receber o contrato original ou o extrato detalhado? | Não | Conferir a dívida |
| 6 | Quais as datas de cada parcela e como pago (boleto, Pix)? Por canal oficial? | Sim | Evitar golpe e atraso |
| 7 | O que acontece se eu atrasar uma parcela do acordo? | Sim | Conhecer a consequência |
| 8 | Posso receber a proposta por escrito antes de pagar? | Sim | Ter comprovação |
| 9 | Depois do pagamento, quando a dívida deixa de constar em aberto? Como recebo a quitação? | Sim | Ter prova da quitação |
| 10 | Qual é o prazo de validade da proposta? | Não | Planejar as 48h |
| 11 | Anotei nome do atendente, protocolo, data e hora? | Sim | Registro |
| 12 | O contato foi por canal oficial (contrato, app ou site oficial)? | Sim | Segurança |
| 13 | A dívida é minha e o valor confere com meus registros? | Sim | Conferir antes de pagar |
| 14 | A parcela cabe no Orçamento do Mês sem atrasar uma conta essencial? | Sim | Sustentar o acordo |
| 15 | Entendi o custo total e não há pressão para decidir agora? | Sim | Decisão consciente |
| 16 | Já esperei 48 horas antes de aceitar? | Sim | Regra das 48h |

**Linhas de resultado**
- A22: `Respostas "Sim"` · E22 `=IF(E$4="(sem dívida)","",COUNTIF(E5:E20,"Sim"))` (copiar até I22)
- A23: `Obrigatórias respondidas "Sim"` · E23 `=IF(E$4="(sem dívida)","",COUNTIFS($C$5:$C$20,"Sim",E5:E20,"Sim"))`
- A24: `Total de obrigatórias` · E24 `=COUNTIF($C$5:$C$20,"Sim")`
- A25: `Pronto para decidir?` · E25 `=IF(E$4="(sem dívida)","",IF(E23=E24,"Pode decidir (aguarde 48h)","Faltam respostas"))`
- Observação em A27: `O semáforo é só um lembrete. Ele não garante que o acordo seja bom para você.`

**Formatação condicional**
1. `E5:I20`: `Sim` → fundo verde `#D3F9D8`; `Não` → fundo vermelho `#FFC9C9`; `Aguardando` → fundo amarelo `#FFF3BF`.
2. `E25:I25`: `Pode decidir (aguarde 48h)` → fundo verde; `Faltam respostas` → fundo laranja.
3. `E4:I4`, fórmula `=E$4="(sem dívida)"` → texto cinza.

**Células de entrada:** E5:I20. **Fórmulas:** E4:I4, E22:I25.

---

## 7. Aba `Metas e Reserva`

**Finalidade:** metas simples e a escada de reserva de emergência em 3 degraus.

**Bloco A — Metas** (A3: `METAS`; cabeçalho na linha 4; dados nas linhas **5 a 12**, 8 metas)

| Col | Cabeçalho | Tipo | Exemplo | Fórmula / validação |
|---|---|---|---|---|
| A | Meta | texto | Fechar o Degrau 1 da reserva | Livre |
| B | Valor alvo (R$) | moeda | 450,33 | Decimal ≥ 0 |
| C | Já guardado (R$) | moeda | 60,00 | Decimal ≥ 0 |
| D | Falta (R$) | moeda | 390,33 | `=IF(B5="","",MAX(0,B5-C5))` |
| E | % concluído | percentual | 13% | `=IF(OR(B5="",B5=0),"",MIN(1,C5/B5))` |
| F | Aporte mensal planejado (R$) | moeda | 40,00 | Decimal ≥ 0 |
| G | Meses estimados | número | 10 | `=IF(OR(B5="",F5="",F5=0),"",ROUNDUP(D5/F5,0))` |

- Linha 13 (totais): A13 `Total` · B13 `=SUM(B5:B12)` · C13 `=SUM(C5:C12)` · D13 `=SUM(D5:D12)` · F13 `=SUM(F5:F12)`.
- Nota em A14: `Meses estimados é só uma divisão (falta ÷ aporte), sem juros. Não é previsão nem promessa.`

**Bloco B — Reserva de emergência** (A16: `RESERVA DE EMERGÊNCIA — COMEÇANDO COM POUCO`)
- A17: `Gasto mensal essencial (automático)` · B17 `=IF('Orçamento do Mês'!K16>0,'Orçamento do Mês'!K16,'Orçamento do Mês'!J16)`
- A18: `Valor já guardado na reserva (você preenche)` · B18 entrada (decimal ≥ 0)
- Cabeçalho linha 20: A `Degrau`, B `Alvo (R$)`, C `% atingido`, D `Falta (R$)`
- A21 `Degrau 1: ≈ 1 semana de essenciais` · B21 `=B17/4` · C21 `=IF(B21=0,0,MIN(1,$B$18/B21))` · D21 `=MAX(0,B21-$B$18)`
- A22 `Degrau 2: 1 mês de essenciais` · B22 `=B17` · C22 e D22 iguais (referenciando a própria linha)
- A23 `Degrau 3: 3 meses de essenciais` · B23 `=B17*3` · C23 e D23 iguais
- Nota A24: `Não é recomendação de investimento. Onde guardar o dinheiro é decisão sua. Comece pelo Degrau 1 e fique nele o tempo que precisar.`

**Bloco C — Registro de aportes** (A26: `Mês`, B26: `Valor guardado (R$)`, C26: `Acumulado (R$)`; linhas **27 a 38**, 12 meses)
- A27:A38 entrada (texto livre, ex.: `Jan/2027`); B27:B38 entrada (decimal); C27 `=IF(B27="","",SUM($B$27:B27))` (copiar até C38).

**Formatação condicional**
1. `E5:E12` e `C21:C23`: barra de dados (verde) de 0 a 1 (no Excel, "Barras de dados" com mínimo 0 e máximo 1; no Google Planilhas, escala de cores de branco a verde).
2. `C21:C23`: igual a 1 → texto verde negrito.
3. `G5:G12`: maior que 24 → texto laranja (prazo longo; sugerir revisar o aporte).

**Células de entrada:** A5:C12, F5:F12, B18, A27:B38. **Fórmulas:** D5:E12, G5:G12, B13:F13, B17, B21:D23, C27:C38.

---

## 8. Aba `Resumo` (painel)

**Finalidade:** visão geral do mês. Tudo é fórmula; nenhuma célula de entrada além do que vem das outras abas.

- A1: `Resumo do mês` · B2: `=IF('Orçamento do Mês'!B2="","",'Orçamento do Mês'!B2)`
- Cabeçalho na linha 4: A `Indicador`, B `Previsto (R$)`, C `Realizado (R$)`, D `% da renda (realizado)`

| Linha | A (rótulo) | B | C | D |
|---|---|---|---|---|
| 5 | Entradas | `='Orçamento do Mês'!B11` | `='Orçamento do Mês'!C11` | |
| 6 | Gastos essenciais | `='Orçamento do Mês'!J16` | `='Orçamento do Mês'!K16` | `=IF(C$5=0,0,C6/C$5)` |
| 7 | Gastos ajustáveis | `='Orçamento do Mês'!J17` | `='Orçamento do Mês'!K17` | `=IF(C$5=0,0,C7/C$5)` |
| 8 | Gastos de escolha | `='Orçamento do Mês'!J18` | `='Orçamento do Mês'!K18` | `=IF(C$5=0,0,C8/C$5)` |
| 9 | Total de gastos | `='Orçamento do Mês'!D56` | `='Orçamento do Mês'!E56` | `=IF(C$5=0,0,C9/C$5)` |
| 10 | **Saldo do mês** | `=B5-B9` | `=C5-C9` | |
| 11 | (info) Parcelas de acordos já incluídas nos gastos | `='Orçamento do Mês'!D16` | `='Orçamento do Mês'!E16` | |

**Dívidas** (A13: `DÍVIDAS EM ABERTO`)
- A14 `Dívidas listadas` · B14 `=COUNTA('Contas Atrasadas'!B5:B34)`
- A15 `Total atual cobrado (sem quitadas) (R$)` · B15 `='Contas Atrasadas'!E2`
- A16 `Com acordo fechado` · B16 `=COUNTIF('Contas Atrasadas'!L5:L34,"Acordo fechado")`
- A17 `Ainda sem contato` · B17 `=COUNTIF('Contas Atrasadas'!L5:L34,"Ainda não contatei")`

**Gastos dos 7 dias** (A19: `GASTOS DE 7 DIAS`)
- A20 `Total (R$)` · B20 `='Gastos 7 Dias'!I8`
- A21 `Média por dia (R$)` · B21 `='Gastos 7 Dias'!I10`
- A22 `% essencial` · B22 `='Gastos 7 Dias'!J5`
- A23 `% ajustável` · B23 `='Gastos 7 Dias'!J6`
- A24 `% escolha` · B24 `='Gastos 7 Dias'!J7`

**Reserva** (A26: `RESERVA`)
- A27 `Valor guardado (R$)` · B27 `='Metas e Reserva'!B18`
- A28 `Degrau atual` · B28 `=IF('Metas e Reserva'!B17=0,"Preencha o orçamento",IF('Metas e Reserva'!B18>='Metas e Reserva'!B23,"Degrau 3 atingido",IF('Metas e Reserva'!B18>='Metas e Reserva'!B22,"Degrau 2 atingido",IF('Metas e Reserva'!B18>='Metas e Reserva'!B21,"Degrau 1 atingido","Ainda no começo"))))`

**Mensagem do mês** (A30: `LEITURA DO MÊS`)
- A31: `=IF('Orçamento do Mês'!C11=0,"Preencha as entradas realizadas do mês.",IF(C10<0,"Os gastos passaram das entradas neste mês. Comece olhando Escolha e Ajustável.","As entradas cobriram os gastos registrados neste mês."))`

**Gráfico:** um gráfico de pizza (ou rosca) com `A6:A8` como rótulos e `C6:C8` como valores, título `Gastos realizados por categoria`, posicionado ao lado da tabela (colunas F a L, linhas 4 a 20). Se `C6:C8` estiverem vazios, o gráfico fica vazio (aceitável).

**Formatação condicional**
1. `B10:C10`: menor que 0 → fundo vermelho `#FFC9C9`; maior ou igual a 0 → fundo verde `#D3F9D8`.
2. `D6:D9`: barra de dados (azul).
3. `B17`: maior que 0 → fundo amarelo `#FFE066`.
4. `A31`: negrito, quebra de texto, mesclar A31:D33.

---

## 9. Aba `Exemplo Preenchido`

**Finalidade:** mostrar dados **fictícios** para o usuário ver como fica. Todos os valores aqui são digitados (valores fixos, sem referências a outras abas) e os totais usam fórmulas locais simples. No topo, em A1 (fundo laranja claro, negrito): `EXEMPLO FICTÍCIO. Os dados abaixo foram inventados para ilustrar o método e não representam ninguém. Não digite nesta aba: use as outras.`

Estrutura: quatro blocos, um sob o outro, separados por duas linhas em branco.

### Bloco 1 — Gastos 7 dias (cabeçalho A3:E3: Data, Descrição, Valor (R$), Classificação, Forma de pagamento; dados nas linhas 4 a 17)

| Data | Descrição | Valor (R$) | Classificação | Forma |
|---|---|---|---|---|
| 01/03/2027 | Pão e leite | 18,50 | Essencial | Dinheiro |
| 01/03/2027 | Ônibus ida e volta | 9,00 | Essencial | Débito |
| 02/03/2027 | Almoço na rua | 28,00 | Ajustável | Débito |
| 02/03/2027 | Ônibus ida e volta | 9,00 | Essencial | Débito |
| 03/03/2027 | Mercado da semana | 142,30 | Essencial | Débito |
| 03/03/2027 | Aplicativo de delivery | 46,90 | Escolha | Crédito |
| 04/03/2027 | Ônibus ida e volta | 9,00 | Essencial | Débito |
| 04/03/2027 | Cafezinho no trabalho | 7,50 | Escolha | Dinheiro |
| 05/03/2027 | Remédio | 31,40 | Essencial | Pix |
| 05/03/2027 | Recarga de celular | 20,00 | Essencial | Pix |
| 06/03/2027 | Lanche com amigos | 38,00 | Escolha | Pix |
| 06/03/2027 | Assinatura de streaming | 29,90 | Escolha | Crédito |
| 07/03/2027 | Botijão de gás | 105,00 | Essencial | Pix |
| 07/03/2027 | Padaria | 15,20 | Ajustável | Dinheiro |

Linhas de totais (abaixo da tabela, linha 19 em diante), com SUMIF local sobre `C4:C17` e `D4:D17`: Essencial, Ajustável, Escolha, Total, Média por dia (total ÷ 7).

### Bloco 2 — Orçamento do mês (cabeçalho: Item, Bloco, Categoria, Previsto, Realizado, Diferença)

Entradas: `Salário líquido` previsto 1.850,00 / realizado 1.850,00; `Renda extra / bicos` previsto 250,00 / realizado 180,00. Total de entradas: previsto 2.100,00 / realizado 2.030,00.

| Item | Bloco | Categoria | Previsto | Realizado | Diferença |
|---|---|---|---|---|---|
| Parcelas de acordos | Fixo | Essencial | 150,00 | 150,00 | 0,00 |
| Aluguel | Fixo | Essencial | 650,00 | 650,00 | 0,00 |
| Energia | Variável | Essencial | 98,00 | 105,00 | −7,00 |
| Água | Variável | Essencial | 45,00 | 45,00 | 0,00 |
| Internet e celular | Fixo | Essencial | 99,90 | 99,90 | 0,00 |
| Mercado | Variável | Essencial | 520,00 | 548,00 | −28,00 |
| Transporte | Variável | Essencial | 180,00 | 172,00 | 8,00 |
| Remédios e saúde | Variável | Essencial | 40,00 | 31,40 | 8,60 |
| Lanches e almoço fora | Variável | Ajustável | 90,00 | 118,00 | −28,00 |
| Roupas e calçados | Variável | Ajustável | 60,00 | 0,00 | 60,00 |
| Delivery | Variável | Escolha | 80,00 | 126,80 | −46,80 |
| Assinaturas | Fixo | Escolha | 29,90 | 29,90 | 0,00 |
| Lazer e saídas | Variável | Escolha | 50,00 | 70,00 | −20,00 |

### Bloco 3 — Contas atrasadas (cabeçalho: Nº, Credor, Tipo, Valor original, Valor atual, Prioridade, Ordem, Status, Parcela do acordo)

| Nº | Credor | Tipo | Original | Atual | Prior. | Ordem | Status | Parcela |
|---|---|---|---|---|---|---|---|---|
| 1 | Loja de móveis | Loja/Crediário | 800,00 | 1.150,00 | 2 | 2 | Acordo fechado | 150,00 |
| 2 | Companhia de energia | Energia/Água/Gás | 210,00 | 236,50 | 1 | 1 | Proposta recebida | |
| 3 | Cartão do banco X | Cartão de crédito | 1.400,00 | 2.380,00 | 2 | 3 | Pedi informações | |

(No acordo da loja: valor do acordo 900,00 em 6 parcelas de 150,00. Dívidas e credores são inventados.)

### Bloco 4 — Metas e reserva
Metas: `Fechar o Degrau 1 da reserva` alvo 450,33, guardado 60,00, aporte 40,00; `Quitar a conta de energia atrasada` alvo 236,50, guardado 0,00, aporte 50,00. Gasto mensal essencial (realizado): 1.801,30. Valor já guardado: 60,00.

---

## 10. Resultados esperados do exemplo (para testar as fórmulas)

Para testar, digite os dados do exemplo nas abas de uso (em uma cópia do arquivo) e confira. Se algum número divergir, há erro de fórmula.

**`Gastos 7 Dias`** (com `B2 = 01/03/2027`): Essencial `I5 = 344,20` (67,5%); Ajustável `I6 = 43,20` (8,5%); Escolha `I7 = 122,30` (24,0%); Total `I8 = 509,70`; Sem classificação `I9 = 0`; Média `I10 = 72,81`; Maior gasto `I11 = 142,30`; Lançamentos `I12 = 14`. Totais por dia (M5:M11): 27,50 · 37,00 · 189,20 · 16,50 · 51,40 · 67,90 · 120,20.

**`Contas Atrasadas`:** `B2 = 3`; `E2 = 3.766,50`; `J2 = 150,00` (só a loja está como "Acordo fechado"); prioridades usadas 2, 1, 2; ordens 2, 1, 3.

**`Orçamento do Mês`** (com a linha 16 automática: `D16 = 150,00` e `E16 = 150,00` digitado): previsto Essencial `J16 = 1.782,90`, Ajustável `J17 = 150,00`, Escolha `J18 = 159,90`, total `J19 = 2.092,80`; realizado Essencial `K16 = 1.801,30`, Ajustável `K17 = 118,00`, Escolha `K18 = 226,70`, total `K19 = 2.146,00`. Fixo previsto `J23 = 929,80`, Variável `J24 = 1.163,00` (corrigido na v0.2.0: o texto anterior, 1.072,80 e 1.020,00, não batia com a classificação da própria tabela do Bloco 2). `B11 = 2.100,00`, `C11 = 2.030,00`. Saldo previsto `J28 = 7,20`; saldo realizado `J29 = −116,00`. `L16 = 88,7%`, `L17 = 5,8%`, `L18 = 11,2%`, `L19 = 105,7%`.

**`Perguntas ao Credor`:** E4 = Companhia de energia, F4 = Loja de móveis, G4 = Cartão do banco X, H4 e I4 = (sem dívida).

**`Metas e Reserva`:** linha 5: `D5 = 390,33`, `E5 = 13%`, `G5 = 10`; linha 6: `D6 = 236,50`, `G6 = 5`. `B17 = 1.801,30`; `B21 = 450,33`, `B22 = 1.801,30`, `B23 = 5.403,90`; com `B18 = 60`: `C21 = 13%`, `D21 = 390,33`.

**`Resumo`:** saldo previsto `B10 = 7,20`, realizado `C10 = −116,00` (fundo vermelho); mensagem A31 = "Os gastos passaram das entradas neste mês. Comece olhando Escolha e Ajustável."; `B28 = "Ainda no começo"`.

## 11. Entrega ao cliente (sugestões para o responsável pela montagem)

- Exportar como `.xlsx` (nome de arquivo: `mes-no-controle-v1.xlsx`) e gerar link de cópia no Google Planilhas ("Fazer uma cópia").
- Proteger as células de fórmula sem senha e testar o arquivo em: Excel (Windows), Excel Online, Google Planilhas e Excel/Planilhas no celular (a planilha é pensada para uso no celular; testar a largura das colunas).
- Antes de vender, confirmar que a aba `Exemplo Preenchido` é a única com dados.
