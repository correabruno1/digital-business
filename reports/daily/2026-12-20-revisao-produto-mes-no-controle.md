item: workspace/products/mes-no-controle/ (README, conteudo/01-07, entrega/guia.pdf, entrega/planilha.xlsx) + workspace/sales-pages/mes-no-controle/ (oferta, pagina-vendas, kiwify-cadastro, brief-mensagem)
data: 2026-12-20
parecer: AJUSTES NECESSÁRIOS

bloqueantes:
1. PDF de entrega (módulo 4, p. "Antes de começar: respire") expõe caminho interno de arquivo ao cliente: "(fonte: Serasa, em workspace/research/2026-12-16-nichos.md)". O mesmo texto está em conteudo/04. Trocar por fonte pública (Serasa, Mapa da Inadimplência e Negociação de Dívidas, out/2026) e regerar o PDF. Não pode ir ao cliente assim.
2. Instrução falsa no guia (módulo 7, caixa "Dica", no .md e no PDF): diz que "o Comece Aqui explica como trocar a referência" das fórmulas do Resumo ao duplicar a aba. A aba Comece Aqui (A22) só traz a opção "salve uma cópia do arquivo". Corrigir o texto do guia ou a aba. O cliente seguiria uma orientação que não existe.

ajustes (não bloqueantes, por ordem de importância):
1. Teste em Excel, Google Planilhas e celular ainda não foi feito (CHANGELOG v0.2.0: só LibreOffice). A página promete "Excel ou Google Planilhas". Testar antes de publicar, ou suavizar a promessa.
2. "Garantia legal de 7 dias (art. 49 CDC)": o art. 49 é direito de arrependimento (compra fora do estabelecimento, 7 dias). "Garantia legal" no CDC é outro instituto (vícios, art. 24). Trocar por "direito de arrependimento de 7 dias (art. 49 do CDC)" em pagina-vendas, kiwify-cadastro (descrição longa, e-mail, checkout) e oferta. Resto do texto jurídico está correto e sem exagero.
3. brief-mensagem.md, ângulo 10: diz "ritual de 15 minutos", mas o módulo 7 define a virada de mês em 30 minutos (15 min é a reunião a dois). O brief já pede conferir, mas o gancho está errado como escrito. Corrigir para evitar vídeo com informação incoerente.
4. Página de vendas cita 84,6 milhões (Serasa) sem fonte visível. Colocar "Serasa, Mapa da Inadimplência, out/2026" na própria página. O dado confere (ver fontes). Também sem URL: "concorrência de R$ 2 a R$ 50" (oferta.md), remetida ao arquivo de pesquisa; não verifiquei.
5. Pontos menores: (a) página sem preço e com {{PRECO}}, {{LINK_CHECKOUT}}, {{EMAIL_SUPORTE}} pendentes; (b) FAQ "Vou receber atualizações?" fica com "DADO INDISPONÍVEL" visível ao público, decidir e reescrever; (c) planilha, aba Perguntas ao Credor, coluna D da pergunta 9 ("Garantir o resultado"): trocar por "Ter comprovante de quitação"; (d) "Renda extra / bicos" na aba Orçamento é só rótulo de entrada, sem problema, mas pode disparar filtros automáticos de palavra-chave.

verificações por item:
1. Promessas proibidas: nenhuma. Sem prazo, resultado, renda extra ou "sair das dívidas rápido". Há negativas explícitas (página, README, módulo 7, aviso final). Estimativas de meses na aba de metas vêm rotuladas como "só divisão, sem promessa". OK.
2. Crédito/banco/investimento: nenhuma recomendação. O módulo 3 desaconselha tomar novo crédito para fechar a conta sem indicar produto; módulos 4 e 5 orientam negociar e esperar 48h; módulo 6 e a aba Metas e Reserva trazem "isso não é recomendação de investimento" (também no rodapé do PDF e nas FAQs). Orientação geral. OK.
3. Números reais: só o Serasa 84,6 mi (com fonte na pesquisa; "48% ganham até 1 SM" só no README, com fonte). Todos os exemplos (Marina, R$ 509,70, R$ 2.100, dívidas, parcelas) estão rotulados "fictício". Sem depoimentos, sem vendas, sem alunos. OK, exceto bloqueante 1.
4. Jurídico: art. 49 correto no mérito (confirmado; ver ajuste 2). A Lei do Superendividamento não é citada, o que é seguro. Procon e Defensoria Pública: citados de forma geral e correta. Nenhuma afirmação de prazo de prescrição, "nome limpo" ou direitos específicos. Bom.
5. Página x kit: as 9 abas da página existem de fato (Comece Aqui, Gastos 7 Dias, Orçamento do Mês, Contas Atrasadas, Perguntas ao Credor, Metas e Reserva, Resumo, Exemplo Preenchido, Listas). Os 16 itens de pergunta e a escada de 3 degraus conferem. Os 7 módulos existem e o PDF tem 28 páginas. "8 abas de uso" no checkout está coerente com a nota. A página não promete nada ausente, exceto a compatibilidade não testada (ajuste 1) e a dica do módulo 7 (bloqueante 2). A página diz "kit organiza informações, o resultado depende de você", sem exagero.
6. Qualidade: específico e prático. Tem passo a passo, exercícios, checklists, roteiro de conversa, semáforo de perguntas obrigatórias, mapa de dívida com prioridade e teto de parcela. Guia e planilha conversam bem (cada módulo nomeia a aba; Orçamento puxa parcela de acordo de Contas Atrasadas; Metas puxa gasto essencial do Orçamento). Pontos fracos: sem fonte oficial para prioridade das dívidas (rotulada como sugestão geral, aceitável); o CHANGELOG pede revisão humana do trecho de dívidas (módulos 4 e 5), que continua pendente e recomendada.
7. Kiwify: taxa 8,99% + R$ 2,49 está explicitamente rotulada como fonte secundária (HeroSpark, HostGator, TecMundo), com data de acesso e "confirmar na página oficial". Conta de vendas por mês: tabela com premissas e ressalva "sem nenhuma projeção". OK. Recomendo acrescentar o rótulo "(taxa de fonte secundária)" no cabeçalho da tabela, pois quem lê só a tabela perde o aviso. Taxa e página oficial da Kiwify não confirmadas por mim.

fontes verificadas:
- Serasa, 84,6 mi inadimplentes em out/2026 (+0,4%): https://www.serasa.com.br/imprensa/inadimplencia-cresce-outubro-ritmo-alta-desacelera-serasa/ (confirmado nos trechos da busca, acesso 2026-12-20; 358,5 mi de dívidas e R$ 611 bi aparecem em fonte secundária, não usados no produto).
- CDC art. 49 (7 dias, contratação fora do estabelecimento, especialmente por telefone ou a domicílio; aplica-se a internet): https://mpce.mp.br/decon/duvidas/direito-de-arrependimento/ e https://www.jusbrasil.com.br/topicos/10601327/artigo-49-da-lei-n-8078-de-11-de-setembro-de-1990 (acesso 2026-12-20).
- Taxa Kiwify (8,99% + R$ 2,49): busca não retornou fonte; NÃO verificada. Permanece como fonte secundária, a confirmar no site oficial.
- PDF lido por pdftotext e xlsx por openpyxl (somente leitura); nada alterado.

escopo: o criador do produto respeitou pastas (workspace/). Nenhum material revisado foi editado.
