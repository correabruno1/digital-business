# Status do projeto

Última atualização: 2026-12-16

## Fase atual: 2 — Validação (nicho aprovado: Finanças domésticas)

| Fase | Status |
|---|---|
| 0. Infraestrutura, agentes, permissões | ✅ Concluída |
| 1. Descoberta de nichos (Ciclo 1) | ✅ Concluída — nicho escolhido |
| 2. Validação (oferta afiliada + 10 conteúdos teste) | 🟡 Marca + 4 vídeos prontos (TikTok/YouTube) — links prontos — aguardando publicação |
| 3. Produção (produto próprio + página + 15–20 peças) | ⏸ Bloqueada |
| 4. Otimização + automação agendada | ⏸ Bloqueada |

## Aprovações do usuário
| Item | Status |
|---|---|
| Nicho escolhido | ✅ Finanças domésticas / sair das dívidas (2026-12-16) |
| Oferta afiliada | ✅ Me Poupe! + Equilíbrio Financeiro (condicional) + Casais Inteligentes (D-011) |
| Ideia de produto próprio | ✅ Kit de negociação de dívidas + bônus planilha mensal (D-016) |
| Preço do produto | ✅ R$ 24,90 (teste, D-016) |
| Liberação de publicação | ✅ Peças 01–08 (D-012); 09–10 pendentes da turma do curso; ✅ lote 2 (14 vídeos, D-015) |

## Receita confirmada
R$ 0,00 (nenhuma venda registrada). Meta: R$ 2.000/mês.

## Próxima ação
Usuário: agendar o lote 2 seguindo `publishing/KIT-POSTAGEM-LOTE2.md` (17/12–30/12) e mandar as URLs; trocar a bio do TikTok nos dias com livro quando o registro comercial for aprovado. Orquestrador: product-creator criando o kit em `workspace/products/kit-negociacao-dividas/` → quality-reviewer → copywriter (página de vendas) → aprovação do usuário → escolha da plataforma (Kiwify/Hotmart/Eduzz).

**Atualização 2026-12-16:** perfis configurados pelo usuário. TikTok comercial em análise de documentos (~3 dias, informado pelo usuário): link na bio indisponível até lá. Plano: publicar já os vídeos sem link (01, 04) e os Shorts com oferta (links do canal YouTube já ativos); segurar os TikToks 02 e 05 até a aprovação.

**Publicados 2026-12-16 (sem narração):** TikTok 01 e Shorts 04 (URLs em `publishing/published/`). Versões narradas (voz sintética pt-BR do Windows, cartões esticados para acompanhar a fala, ~52–56s) de 02, 04 e 05 em `workspace/media/narrado/`, geradas por `workspace/scripts/narrar_videos.py`. TikTok: "Registro comercial" (verificação de CNPJ) em análise.

## Histórico
- 2026-12-16 — D-017: contas Eduzz, Kiwify e Hotmart criadas pelo usuário; venda nas 3. Capas do produto, zip de entrega e ficha `workspace/sales-pages/kit-negociacao-dividas/CADASTRO-PLATAFORMAS.md` prontos. E-mail de suporte vitrin3inteligente@gmail.com aplicado; PDF e zip finais gerados. Pendente: cadastro do produto e os 3 links de checkout.
- 2026-12-16 — Produto: Kit Negocie Sem Golpe v0.2 (`workspace/products/kit-negociacao-dividas/`), revisado com 12 fatos verificados em fonte oficial (`reports/daily/2026-12-16-revisao-produto-kit-negociacao.md`). Arquivos de entrega gerados por `scripts/build_kit.py` em `entrega/` (PDF 21 p., Simulador .xlsx com fórmulas conferidas, Bônus .xlsx). Página de vendas em `workspace/sales-pages/kit-negociacao-dividas/` revisada (`reports/daily/2026-12-16-revisao-pagina-vendas-kit.md`), ajustes aplicados; entrega em .xlsx (sem link /copy). Taxas: Eduzz líquido R$ 22,41 (recomendada, confirmar isenção/saque/MEI no painel), Kiwify R$ 20,17, Hotmart R$ 19,94. Pendente do usuário: nome do autor/empresa, e-mail de suporte, plataforma de venda.
- 2026-12-16 — Usuário aprovou lote 2 (D-015) e o produto próprio: kit de negociação de dívidas, R$ 24,90 (D-016). Lote 2 em `publishing/approved/`; kit de postagem `publishing/KIT-POSTAGEM-LOTE2.md`.
- 2026-12-16 — D-014: lote 2 com 14 vídeos em `publishing/drafts/2026-12-16-l2-*.md`. Revisão sem bloqueantes; ajustes em 07, 08 e 14 aplicados (`reports/daily/2026-12-16-revisao-conteudos-lote2.md`). Vídeos narrados (voz sintética, 37–46s) em `workspace/media/narrado/l2-*`; cartões em `workspace/scripts/videos-lote2.json`. `render_cards.py` roda no Windows (fallback Segoe UI, `FFMPEG` via imageio-ffmpeg). Pesquisa de produto próprio concluída (confiança média-baixa).
- 2026-12-16 — Estrutura criada; 7 agentes; skill `discover-niches`; permissões; briefing da 1ª pesquisa. Testes de validação executados (ver README › Testes).
- 2026-12-16 — `/discover-niches` executado: 13 nichos pontuados (37 buscas). Top 3: Finanças domésticas 7,45; Concursos 7,30; Finanças MEI 7,20 — todos confiança média, diferença de 0,25. Revisão: AJUSTES NECESSÁRIOS, sem bloqueantes (`reports/daily/2026-12-16-revisao-nichos.md`). Limitação: hotmart.com inacessível no ambiente de nuvem.
- 2026-12-16 — Usuário escolheu o nicho **Finanças domésticas / sair das dívidas** (D-010).
- 2026-12-16 — Ciclo 2: affiliate-scout levantou 15 ofertas; revisão encontrou 3 bloqueantes (fontes), corrigidos em 1 retrabalho. Recomendadas: Me Poupe! (Amazon), Equilíbrio Financeiro/Cerbasi (Hotmart, condicional), Casais Inteligentes (Amazon, alternativa). Bolso Sem Dívidas rebaixado a reserva (crédito/renda extra). Limitação: WebFetch não resolve hotmart.com/amazon mesmo com host liberado; dados vêm de trechos de busca.
- 2026-12-16 — Usuário escolheu as 3 ofertas sugeridas (D-011). Brief de teste criado.
- 2026-12-16 — `/create-content`: 10 rascunhos em `publishing/drafts/`; revisão sem bloqueantes, ajustes em 6 peças aplicados em 1 retrabalho (`reports/daily/2026-12-16-revisao-conteudos-lote1.md`). Criada planilha `data/analytics/content-metrics.csv`.
- 2026-12-16 — Usuário aprovou as peças 01–08 (D-012); movidas para `publishing/approved/`.
- 2026-12-16 — Marca Vitrin3 Inteligente: kit visual, 4 vídeos (01, 02, 04, 05), guia de publicação, declaração da Amazon nas legendas (D-013). Instagram e Pinterest (03, 06, 07, 08) aguardam criação das contas.
- 2026-12-16 — Kit de postagem `publishing/KIT-POSTAGEM-LOTE1.md` (textos prontos por dia, títulos dos Shorts, links por canal). Links preenchidos nas peças 02 e 05. ASIN 8543101433 conferido (livro correto); 6555640782 conferido pelo usuário no navegador (livro correto).
- 2026-12-16 — IDs de rastreamento recebidos: TikTok `achadinhostt-20`, YouTube `achadinhosyt-20`, reserva `vitrin3inteli-20`. 4 links gerados.
