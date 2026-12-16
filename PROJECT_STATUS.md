# Status do projeto

Última atualização: 2026-12-16

## Fase atual: 2 — Validação (nicho aprovado: Finanças domésticas)

| Fase | Status |
|---|---|
| 0. Infraestrutura, agentes, permissões | ✅ Concluída |
| 1. Descoberta de nichos (Ciclo 1) | ✅ Concluída — nicho escolhido |
| 2. Validação (oferta afiliada + 10 conteúdos teste) | 🟡 10 rascunhos revisados — aguardando aprovação e links do usuário |
| 3. Produção (produto próprio + página + 15–20 peças) | ⏸ Bloqueada |
| 4. Otimização + automação agendada | ⏸ Bloqueada |

## Aprovações do usuário
| Item | Status |
|---|---|
| Nicho escolhido | ✅ Finanças domésticas / sair das dívidas (2026-12-16) |
| Oferta afiliada | ✅ Me Poupe! + Equilíbrio Financeiro (condicional) + Casais Inteligentes (D-011) |
| Ideia de produto próprio | ⏳ pendente |
| Preço do produto | ⏳ pendente |
| Liberação de publicação | ⏳ pendente |

## Receita confirmada
R$ 0,00 (nenhuma venda registrada). Meta: R$ 2.000/mês.

## Próxima ação
Usuário: (1) aprovar as peças 01–08 em `publishing/drafts/` (09–10 só após confirmar turma aberta do curso); (2) cadastrar-se na Amazon Associados/Hotmart e fornecer links por canal; (3) publicar manualmente e registrar métricas em `data/analytics/content-metrics.csv` após 7 dias. Depois: growth-analyst compara peças e canais.

## Histórico
- 2026-12-16 — Estrutura criada; 7 agentes; skill `discover-niches`; permissões; briefing da 1ª pesquisa. Testes de validação executados (ver README › Testes).
- 2026-12-16 — `/discover-niches` executado: 13 nichos pontuados (37 buscas). Top 3: Finanças domésticas 7,45; Concursos 7,30; Finanças MEI 7,20 — todos confiança média, diferença de 0,25. Revisão: AJUSTES NECESSÁRIOS, sem bloqueantes (`reports/daily/2026-12-16-revisao-nichos.md`). Limitação: hotmart.com inacessível no ambiente de nuvem.
- 2026-12-16 — Usuário escolheu o nicho **Finanças domésticas / sair das dívidas** (D-010).
- 2026-12-16 — Ciclo 2: affiliate-scout levantou 15 ofertas; revisão encontrou 3 bloqueantes (fontes), corrigidos em 1 retrabalho. Recomendadas: Me Poupe! (Amazon), Equilíbrio Financeiro/Cerbasi (Hotmart, condicional), Casais Inteligentes (Amazon, alternativa). Bolso Sem Dívidas rebaixado a reserva (crédito/renda extra). Limitação: WebFetch não resolve hotmart.com/amazon mesmo com host liberado; dados vêm de trechos de busca.
- 2026-12-16 — Usuário escolheu as 3 ofertas sugeridas (D-011). Brief de teste criado.
- 2026-12-16 — `/create-content`: 10 rascunhos em `publishing/drafts/`; revisão sem bloqueantes, ajustes em 6 peças aplicados em 1 retrabalho (`reports/daily/2026-12-16-revisao-conteudos-lote1.md`). Criada planilha `data/analytics/content-metrics.csv`.
