# Kit Negocie Sem Golpe

Status: versão 0.2, correções do parecer do quality-reviewer aplicadas (reports/daily/2026-12-16-revisao-produto-kit-negociacao.md). Nome definido pelo copywriter (workspace/sales-pages/kit-negociacao-dividas/posicionamento.md). Decisão de origem: D-016. Preço de teste definido pelo usuário: R$ 24,90 (não alterado aqui). Nada publicado.

## Público e dor
- Brasileiros de orçamento apertado com contas atrasadas, que recebem ligações/mensagens de cobrança, têm medo de golpe e não sabem quanto de parcela cabe no mês.
- Dor registrada em `workspace/research/2026-12-16-ideias-produto-proprio.md` (ideia A, seção 5; bônus = ideia B) e nos vídeos do lote 2 sobre negociar dívidas e contas atrasadas (D-014).

## Transformação prometida (realista)
O comprador sai com: lista de dívidas organizada, valor mensal que cabe no orçamento, mensagens prontas para pedir proposta por escrito, checklist para não cair em golpe e um registro do que foi combinado e pago. **Não promete** desconto, prazo, "limpar nome", aumento de score ou aprovação.

## Nome
Kit Negocie Sem Golpe (decisão do copywriter). Evitar "limpar nome", "sair do vermelho em X dias".

## O que o comprador recebe
| Item | Formato | Arquivo-fonte |
|---|---|---|
| Guia (PDF, estimativa de 18 a 25 páginas) | PDF | `guia.md` |
| Planilha "Simulador de proposta" | Google Sheets (link para fazer cópia) | `planilha-simulador.md` + `planilha-simulador.csv` |
| Bônus: planilha "Contas em dia" | Google Sheets (link para fazer cópia) | `bonus-planilha-contas-em-dia.md` + `bonus-contas-em-dia.csv` |

Conteúdo do guia: lista de dívidas; quanto cabe por mês; ordem de prioridade; por que negociar antes de crédito novo; checklist de preparo; **10 modelos de mensagem** (WhatsApp, e-mail e roteiro de telefone); checklist antigolpe; canais oficiais (genérico); checklist pós-acordo; FAQ; aviso.

## Limitações
- Material educativo; não é consultoria jurídica ou financeira.
- Sem dados sobre vendas ou demanda comprovada (pesquisa de confiança média-baixa).
- Os fatos citados no guia foram conferidos em 2026-12-16 (lista na seção "Fontes" do guia). Itens apoiados só em fonte secundária (MED do Pix, boletim de ocorrência on-line, critérios da Defensoria) estão em texto genérico, sem número. Programas e regras mudam; revisar antes de cada atualização do PDF.
- O guia não cita o valor do mínimo existencial nem prazos do MED, de propósito.
- O CSV não leva fórmulas; elas estão especificadas nos `.md` e precisam ser inseridas no Google Sheets.
- Vários concorrentes gratuitos (modelos de carta etc.) existem; o valor está em organização, antigolpe e simulador, não em "segredo".

## Pendências antes de ficar vendável
1. (Concluído na v0.2) Conferência dos fatos e inclusão da seção Fontes.
2. Montar o PDF e as planilhas (passos abaixo) e testar o link "fazer uma cópia" em conta diferente.
3. Revisão do quality-reviewer (promessas, riscos regulatórios, conteúdo antigolpe).
4. Preencher no PDF os placeholders `{{NOME_AUTOR_OU_EMPRESA}}`, `{{ANO}}` e `{{EMAIL_SUPORTE}}` (usuário define).
5. Página de vendas (copywriter) e escolha da plataforma (usuário, após conferir taxas).
6. Aprovação do usuário para `approved/`.

## Passos para montar o PDF (Google Docs, gratuito)
1. Crie um documento novo no Google Docs. Defina Arquivo > Configuração da página: A4, margens 2 cm.
2. Cole o conteúdo de `guia.md` (ou abra o .md em um editor de texto e copie). Dica: Ferramentas > Preferências > "Detectar Markdown" no Docs converte `#` em títulos e `**` em negrito; senão, aplique estilos manualmente (Título 1 para `#`, Título 2 para `##`, Título 3 para `###`).
3. Converta as tabelas (se não converter sozinhas: Inserir > Tabela) e as citações `>` em caixas (tabela de 1 célula com fundo claro) para os modelos de mensagem.
4. Converta `- [ ]` em caixas de seleção: Formatar > Marcadores e numeração > Lista de verificação.
5. Substitua os placeholders `{{...}}` (autor/empresa, ano, e-mail de suporte).
6. Inserir > Sumário, para gerar o índice automático.
7. Adicione cabeçalho/rodapé com numeração de páginas. Capa simples (opcional: Canva grátis, sem imagens sem licença).
8. Arquivo > Fazer download > Documento PDF. Abra o PDF e confira títulos, tabelas e quebras de página.

## Passos para montar as planilhas (Google Sheets)
**Simulador**
1. Google Sheets > Planilha em branco. Arquivo > Configurações > Local: Brasil.
2. Renomeie a primeira aba para "Simulador" e importe o CSV: Arquivo > Importar > Upload > `planilha-simulador.csv`, tipo de separador: Personalizado `;` (ou Detectar automaticamente), "Substituir planilha atual". Confira se `1200,00` apareceu como número; se aparecer como texto, selecione a coluna e aplique Formatar > Número > Moeda.
3. Crie as outras abas (Instruções, Orçamento, Resumo, Registro) conforme `planilha-simulador.md` e coloque as fórmulas nas colunas A, J, K, L, N e na linha de totais. A coluna "Valor da dívida" usa o valor cobrado hoje.
4. Aplique listas suspensas, validações, formatação condicional e proteção descritas no .md.
5. Teste: mude o valor de uma parcela, veja Resumo e alertas. Confira se o exemplo reproduz os totais do .md (soma das parcelas R$ 380,00; disponível R$ 450,00).
6. Compartilhe: Compartilhar > Acesso geral > "Qualquer pessoa com o link" como **Leitor**. Copie o link e troque `/edit...` no final por `/copy`. Ao abrir o link, o Google pede para "Fazer uma cópia".
7. Teste o link `/copy` em janela anônima ou outra conta.

**Contas em dia (bônus)**
1. Nova planilha; importe `bonus-contas-em-dia.csv` na aba "Mês" (mesmos passos).
2. Apague as linhas de totais importadas e coloque as fórmulas de `bonus-planilha-contas-em-dia.md` (linhas 35 a 43).
3. Aplique listas e validações; proteja colunas calculadas.
4. Compartilhe com link `/copy`, como acima.

## Entrega ao comprador
Pelo recurso de entrega da plataforma de vendas (a definir): PDF + um PDF/página curto com os dois links `/copy`. Não incluir links reais aqui; guardar links em local fora do versionamento se a planilha for tratada como ativo.

## Fatos verificados no guia (v0.2)
Resolvidos conforme o parecer e listados na seção "Fontes" do `guia.md`: Registrato, mínimo existencial/Lei 14.181, serviços de orientação, Serasa Limpa Nome (empresa privada), Desenrola (etapa das famílias encerrada em 31/08/2026), Consumidor.gov.br, Procon, Defensoria, MED do Pix, boletim de ocorrência on-line, baixa após quitação (Súmula 548 do STJ) e guarda de comprovantes.
