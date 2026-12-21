# Status do projeto

Última atualização: 2026-12-20

## Fase atual: 3 — Produção do produto próprio + automação (D-015, D-016)

| Fase | Status |
|---|---|
| 0. Infraestrutura, agentes, permissões | ✅ Concluída |
| 1. Descoberta de nichos (Ciclo 1) | ✅ Concluída — nicho escolhido |
| 2. Validação (oferta afiliada + 10 conteúdos teste) | ✅ 14 vídeos publicados/agendados pelo usuário (2026-12-20) — métricas pendentes |
| 3. Produção (produto próprio + página + 15–20 peças) | 🟡 Produto pronto e revisado (v0.2.1) — preço aprovado R$ 29,90 (D-017) — aguardando cadastro na Kiwify |
| 4. Otimização + automação agendada | 🟡 Ciclo semanal agendado (domingos 19h17) · publicação YouTube pronta, aguardando autorização |

## Aprovações do usuário
| Item | Status |
|---|---|
| Nicho escolhido | ✅ Finanças domésticas / sair das dívidas (2026-12-16) |
| Oferta afiliada | ✅ Me Poupe! + Equilíbrio Financeiro (condicional) + Casais Inteligentes (D-011) |
| Ideia de produto próprio | ✅ Kit Mês no Controle (planilha + guia) — D-015 |
| Preço do produto | ✅ R$ 29,90 (D-017) |
| Liberação de publicação | ✅ Peças 01–08 (D-012) e 11–20 (D-014); 09–10 pendentes da turma do curso |

## Receita confirmada
R$ 0,00 (nenhuma venda registrada). Meta: R$ 2.000/mês.

## Próxima ação
**Usuário (uma vez):**
1. Criar conta na **Kiwify**, cadastrar o produto com os textos de `workspace/sales-pages/mes-no-controle/kiwify-cadastro.md` e os arquivos de `workspace/products/mes-no-controle/entrega/`; informar o **link de checkout** ao orquestrador.
2. Ligar a **publicação automática do YouTube**: `publishing/SETUP-YOUTUBE-AUTOMATICO.md` (~15 min).
3. TikTok: 1x por semana/mês, subir o lote listado em `publishing/tiktok/`.
**Link de venda do produto:** (vazio — preencher quando a Kiwify estiver no ar)

## Histórico
- 2026-12-16 — Estrutura criada; 7 agentes; skill `discover-niches`; permissões; briefing da 1ª pesquisa. Testes de validação executados (ver README › Testes).
- 2026-12-16 — `/discover-niches` executado: 13 nichos pontuados (37 buscas). Top 3: Finanças domésticas 7,45; Concursos 7,30; Finanças MEI 7,20 — todos confiança média, diferença de 0,25. Revisão: AJUSTES NECESSÁRIOS, sem bloqueantes (`reports/daily/2026-12-16-revisao-nichos.md`). Limitação: hotmart.com inacessível no ambiente de nuvem.
- 2026-12-16 — Usuário escolheu o nicho **Finanças domésticas / sair das dívidas** (D-010).
- 2026-12-16 — Ciclo 2: affiliate-scout levantou 15 ofertas; revisão encontrou 3 bloqueantes (fontes), corrigidos em 1 retrabalho. Recomendadas: Me Poupe! (Amazon), Equilíbrio Financeiro/Cerbasi (Hotmart, condicional), Casais Inteligentes (Amazon, alternativa). Bolso Sem Dívidas rebaixado a reserva (crédito/renda extra). Limitação: WebFetch não resolve hotmart.com/amazon mesmo com host liberado; dados vêm de trechos de busca.
- 2026-12-16 — Usuário escolheu as 3 ofertas sugeridas (D-011). Brief de teste criado.
- 2026-12-16 — `/create-content`: 10 rascunhos em `publishing/drafts/`; revisão sem bloqueantes, ajustes em 6 peças aplicados em 1 retrabalho (`reports/daily/2026-12-16-revisao-conteudos-lote1.md`). Criada planilha `data/analytics/content-metrics.csv`.
- 2026-12-16 — Usuário aprovou as peças 01–08 (D-012); movidas para `publishing/approved/`.
- 2026-12-16 — Marca Vitrin3 Inteligente: kit visual, 4 vídeos (01, 02, 04, 05), guia de publicação, declaração da Amazon nas legendas (D-013). Instagram e Pinterest (03, 06, 07, 08) aguardam criação das contas.
- 2026-12-16 — IDs de rastreamento recebidos: TikTok `achadinhostt-20`, YouTube `achadinhosyt-20`, reserva `vitrin3inteli-20`. 4 links gerados.
- 2026-12-16 — Lote 2 (peças 11–20, TikTok/Shorts): brief, 10 rascunhos + 10 vídeos em `publishing/drafts/` e `publishing/drafts/video/`; revisão sem bloqueantes, ajustes aplicados em 1 retrabalho (`reports/daily/2026-12-16-revisao-conteudos-lote2.md`). Aprovado pelo usuário (D-014).
- 2026-12-20 — Usuário publicou/agendou os vídeos dos lotes 1 e 2 e criou as contas. Aprovou produto próprio (D-015) e operação autônoma com aprovação automática pelo revisor (D-016).
- 2026-12-20 — Produto Mês no Controle v0.2.1 (planilha 9 abas testada 66/66 + guia PDF 28 p.), página de vendas e textos Kiwify; revisão com 2 bloqueantes corrigidos. Voz automática (Piper) nos vídeos; publicador YouTube (GitHub Actions) pronto; ciclo semanal agendado (domingo 19h17, notificação push).

- 2026-12-21 — Preço aprovado R$ 29,90 (D-017). 1º ciclo semanal (20/12) falhou no setup (download da voz); corrigido com a voz versionada no repo (D-018).
