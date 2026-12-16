# Especificação: bônus "Contas em dia" (planilha mensal, Google Sheets)

Objetivo: uma folha simples por mês para ver o que entra, o que vence e o que sobra, e assim saber quanto realmente pode ir para acordos de dívida. Não é consultoria financeira.

Configurações gerais: local da planilha = Brasil; moeda R$ #.##0,00; fórmulas em português com ponto e vírgula. Células amarelas = preenchimento do usuário; exemplo em fundo cinza, marcado "EXEMPLO FICTÍCIO – apague antes de usar". Proteger colunas calculadas e linhas de total.

Estrutura: uma aba "Mês" (modelo). O usuário duplica a aba a cada mês (clique direito na aba > Duplicar) e renomeia (ex.: "2027-01").

## Layout da aba "Mês"

Linha 1: título. B1 = mês de referência (texto, ex.: "janeiro/2027").
Linha 3 = cabeçalho da tabela. Colunas:

| Col. | Cabeçalho | Tipo |
|---|---|---|
| A | Seção | lista suspensa: `Entrada`, `Conta fixa`, `Variável`, `Parcela de acordo` |
| B | Item | texto |
| C | Dia do vencimento | número 1 a 31 (validação); vazio para entradas e variáveis |
| D | Previsto (R$) | número >= 0 |
| E | Realizado (R$) | número >= 0 |
| F | Situação | lista suspensa: `A vencer`, `Pago`, `Atrasado`, `Recebido`, `Negociando` |
| G | Alerta | calculado |
| H | Observações | texto |

Linhas 4 a 33: itens (30 linhas). Totais a partir da linha 35.

Fórmula da coluna G (arraste de G4 até G33):
`=SE(E(F4="A vencer";C4<>"";C4<=DIA(HOJE())+2;C4>=DIA(HOJE()));"Vence em até 2 dias";"")`

Ela só avisa corretamente na aba do mês corrente (usa a data de hoje) e não cobre vencimentos na virada do mês. Informar isso na aba de instruções.

## Totais e saldo (a partir da linha 35)

| Célula | Rótulo | Fórmula |
|---|---|---|
| A35 | Entradas previstas | D35: `=SOMASE($A$4:$A$33;"Entrada";D$4:D$33)` ; E35: mesma com E |
| A36 | Contas fixas | D36: `=SOMASE($A$4:$A$33;"Conta fixa";D$4:D$33)` ; E36 idem |
| A37 | Variáveis | D37: `=SOMASE($A$4:$A$33;"Variável";D$4:D$33)` ; E37 idem |
| A38 | Parcelas de acordo | D38: `=SOMASE($A$4:$A$33;"Parcela de acordo";D$4:D$33)` ; E38 idem |
| A39 | Total de saídas | D39: `=SOMA(D36:D38)` ; E39: `=SOMA(E36:E38)` |
| A40 | **Saldo do mês** | D40: `=D35-D39` ; E40: `=E35-E39` |
| A41 | Situação | B41: `=SE(D40>=0;"Previsto: o mês fecha";"Previsto: faltam "&TEXTO(-D40;"R$ #.##0,00"))` |
| A42 | Valor para acordos (sobra antes das parcelas) | D42: `=MÁXIMO(0;D35-D36-D37)` |
| A43 | Itens atrasados | D43: `=CONT.SE(F4:F33;"Atrasado")` |

D42 mostra quanto sobra **antes** de parcelas de acordo; use esse número como "disponível para dívidas" na aba Orçamento do Simulador.

## Exemplo preenchido (valores FICTÍCIOS)

| Seção | Item | Dia | Previsto | Realizado | Situação |
|---|---|---|---|---|---|
| Entrada | Salário (exemplo) | | 1.800,00 | 1.800,00 | Recebido |
| Entrada | Trabalho extra (exemplo) | | 200,00 | 0,00 | A vencer |
| Conta fixa | Aluguel | 5 | 700,00 | 700,00 | Pago |
| Conta fixa | Energia | 10 | 120,00 | 120,00 | Pago |
| Conta fixa | Água | 12 | 50,00 | 0,00 | A vencer |
| Conta fixa | Internet | 15 | 100,00 | 0,00 | A vencer |
| Conta fixa | Transporte | 1 | 200,00 | 200,00 | Pago |
| Variável | Mercado | | 450,00 | 210,00 | A vencer |
| Variável | Farmácia | | 60,00 | 0,00 | A vencer |
| Variável | Outros | | 70,00 | 25,00 | A vencer |
| Parcela de acordo | Parcela do acordo da energia (exemplo) | 20 | 70,00 | 0,00 | A vencer |
| Parcela de acordo | Parcela do acordo da loja (exemplo) | 20 | 80,00 | 0,00 | A vencer |

Totais do exemplo (previsto): entradas R$ 2.000,00; contas fixas R$ 1.170,00; variáveis R$ 580,00; parcelas de acordo R$ 150,00; total de saídas R$ 1.900,00; saldo R$ 100,00; valor para acordos (antes das parcelas) R$ 250,00.

Observação: neste exemplo o valor para acordos é R$ 250,00 e as parcelas somam R$ 150,00; sobra R$ 100,00 de folga. Os números são inventados só para mostrar a conta.

## Como o bônus se conecta ao Simulador

1. Preencha a aba "Mês" com seus valores reais.
2. Leia D42 (valor para acordos).
3. Use esse valor, descontada a margem de imprevistos, como "Disponível para dívidas" no Simulador.

## Dicas de uso (para o PDF ou README)

- Preencha uma vez por semana, 10 minutos.
- Use "Previsto" no começo do mês e "Realizado" ao longo do mês.
- Se o saldo previsto for negativo, não feche acordos que aumentem o problema; veja o guia (Passo 2).
