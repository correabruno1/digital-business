# CHANGELOG — Kit "Mês no Controle"

## v0.2.0 — 2026-12-20 (arquivos de entrega gerados)
- Gerada `entrega/Mes-no-Controle-planilha.xlsx` por `scripts/build_planilha.py` (openpyxl): 9 abas, fórmulas em inglês, listas suspensas, formatação condicional, painéis, gráfico de pizza no Resumo, identidade visual (#0F3D3E, #F7F3E9, #3DDC97, #FFC857), sem proteção de células. Só a aba "Exemplo Preenchido" tem dados.
- Teste das fórmulas (`scripts/verify_planilha.py`): dados do exemplo digitados numa cópia, recalculados no LibreOffice headless e comparados com a seção 10 da spec: 66 conferências, 0 divergências, 0 células com erro (também na planilha de entrega vazia).
- Erro na spec corrigido: Fixo/Variável previstos do exemplo eram 1.072,80 / 1.020,00 e não batiam com a classificação da tabela do Bloco 2; o correto é 929,80 / 1.163,00 (soma continua 2.092,80). Percentuais 13% da spec conferem por arredondamento.
- Gerado `entrega/Mes-no-Controle-guia.pdf` (28 páginas, A4) por `scripts/build_guia.py` (reportlab): capa, sumário, apresentação, como usar, 7 módulos e aviso legal; rodapé "Vitrin3 Inteligente · Não é recomendação de investimento".
- Ainda NÃO testado: Excel, Google Planilhas e celular (só LibreOffice).

## v0.1.0 — 2026-12-20 (rascunho de conteúdo)
- Criado o README (público, dor, transformação, sumário, formato, limitações, aviso legal).
- Criados 7 módulos do guia em `conteudo/` (01 a 07), cada um ligado a uma aba da planilha.
- Criada a especificação da planilha em `templates/planilha-spec.md`: 9 abas (Comece Aqui, Gastos 7 Dias, Orçamento do Mês, Contas Atrasadas, Perguntas ao Credor, Metas e Reserva, Resumo, Exemplo Preenchido, Listas), fórmulas, validações e formatação condicional.
- Base: D-015 (DECISIONS.md), nicho 1 de `workspace/research/2026-12-16-nichos.md` e regras de `workspace/scripts/2026-12-16-brief-teste-ciclo2.md`.

## Pendências para ficar vendável (v0.2 em diante)
1. ~~**Montar o .xlsx**~~ (feito na v0.2.0; falta testar em Excel/Google Planilhas/celular) a partir de `templates/planilha-spec.md` e testar no Excel e no Google Planilhas (fórmulas nunca foram executadas; foram escritas com base na spec).
2. **Conferir fórmulas e a aba "Exemplo Preenchido"** contra os valores esperados na spec (seção "Resultados esperados do exemplo").
3. ~~**Diagramar o guia em PDF**~~ (feito na v0.2.0; revisar visual e decidir sobre as caixas "Aviso") (Canva ou Google Docs) com identidade visual da loja (Vitrin3 Inteligente, se aplicável); decidir se mantém ou não as caixas "Aviso".
4. **Nome final, preço, página de vendas e CTA:** copywriter. Pendente de decisão do usuário: plataforma de venda e entrega (Hotmart/Kiwify etc.), o que exige cadastro e aprovação do usuário.
5. **Revisão do quality-reviewer** (promessas, avisos, CONAR, números sem fonte).
6. **Revisão humana do trecho de dívidas** (módulos 4 e 5): considerar revisão de um profissional habilitado, pois o tema toca em direitos do consumidor.
7. **Política de reembolso e suporte:** definir antes da venda.
8. **Decidir** se a referência a programas oficiais de renegociação deve ser atualizada com fontes datadas antes do lançamento.

## v0.2.1 — 2026-12-20
- Revisão de qualidade: removido caminho interno de fonte (Serasa agora citada publicamente), corrigida a dica de "novo mês" no módulo 7, pergunta 9 ao credor ("Ter prova da quitação"). PDF e planilha regerados; teste de fórmulas: 66/66, 0 erros.
