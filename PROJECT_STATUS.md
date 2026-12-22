# Status do projeto

Última atualização: 2026-12-22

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
**Atualização 2026-12-16 (produto):** usuário cadastrou o Kit Negocie Sem Golpe na Eduzz, Kiwify e Hotmart seguindo `CADASTRO-PLATAFORMAS.md`. Pendente do usuário: compra de teste, confirmar aprovação do produto em cada plataforma e enviar os 3 links de checkout. Orquestrador: com os links, preencher `{{LINK_CHECKOUT}}`, registrar em `data/affiliate-offers/links.csv` e produzir os vídeos de divulgação do kit.

Usuário: agendar o lote 2 seguindo `publishing/KIT-POSTAGEM-LOTE2.md` (17/12–30/12) e mandar as URLs; trocar a bio do TikTok nos dias com livro quando o registro comercial for aprovado. Orquestrador: product-creator criando o kit em `workspace/products/kit-negociacao-dividas/` → quality-reviewer → copywriter (página de vendas) → aprovação do usuário → escolha da plataforma (Kiwify/Hotmart/Eduzz).

**Atualização 2026-12-16:** perfis configurados pelo usuário. TikTok comercial em análise de documentos (~3 dias, informado pelo usuário): link na bio indisponível até lá. Plano: publicar já os vídeos sem link (01, 04) e os Shorts com oferta (links do canal YouTube já ativos); segurar os TikToks 02 e 05 até a aprovação.

**Publicados 2026-12-16 (sem narração):** TikTok 01 e Shorts 04 (URLs em `publishing/published/`). Versões narradas (voz sintética pt-BR do Windows, cartões esticados para acompanhar a fala, ~52–56s) de 02, 04 e 05 em `workspace/media/narrado/`, geradas por `workspace/scripts/narrar_videos.py`. TikTok: "Registro comercial" (verificação de CNPJ) em análise.

## Histórico
- 2026-12-21 — Vídeo 3 v2 (sem ruído): YouTube programado 22:30 (https://youtube.com/shorts/_MalTFZSidA, antigo excluído); TikTok programado 22:40. Pendente do usuário: excluir no app o TikTok antigo de 22/12 09:00 (web não permite em conteúdo comercial).
- 2026-12-21 — TikTok @vitrin3inteligente1: link na bio depende de conta comercial; no site o TikTok pede verificação de empresa com documentos (usuário). Vigia em `publishing/approved/` ativo nesta sessão para publicar os próximos vídeos com `agendar: sim`.
- 2026-12-21 — D-028: canal YouTube novo @Vitrin3InteligenteBR (conta vitrin3inteligente@gmail.com) criado e configurado. "A mensagem das 23h47" v2 publicado às ~18h no YouTube (https://youtube.com/shorts/-fDCG-4hAWc) e no TikTok @vitrin3inteligente1 às 18:15 (em análise; perfil com foto V3, nome e bio). Aguardando 2 vídeos da sessão de vídeos para 20h e amanhã.
- 2026-12-21 — D-027: agente `publisher` criado (agenda YouTube/TikTok pelo Chrome a partir de `publishing/approved/` com `agendar: sim`); agenda em `data/publishing/agenda.csv`. Aguardando os 3 vídeos do dia da sessão de vídeos.
- 2026-12-21 — Lote 4 (15 vídeos de conversão, 3/dia × 5 dias): roteiros revisados (AJUSTES, sem bloqueantes, aplicados — `reports/daily/2026-12-21-revisao-conteudos-lote4.md`), cartões em `workspace/media/lote4/`, narrados (voz Windows) em `workspace/media/narrado/l4-*`. Aguardando aprovação do usuário.
- 2026-12-21 — D-021: grade 3 vídeos/dia (09h/15h/20h) de conversão do kit; lote 4 (15 roteiros) em produção pelo content-factory. YouTube: Chrome está logado só no canal pessoal; falta o usuário entrar na conta Google do @Vitrin3Inteligente.
- 2026-12-21 — D-020: `narrar_videos.py` passa a usar ElevenLabs (voz Mario pt-BR, YU8EsJtXFMyKMxYtheDk) via API com cache; aguardando `ELEVENLABS_API_KEY` no `.env`.
- 2026-12-21 — Pesquisa "produtos que vendem" (market-researcher): `workspace/research/2026-12-21-produtos-que-vendem.md` + `data/affiliate-offers/candidatos.csv` (19 candidatos, confiança média-baixa; amazon.com.br 503, Hotmart sem comissão visível). Regra Amazon Associados BR confirmada: 3 vendas qualificadas em 180 dias da inscrição — usuário precisa conferir a data de inscrição no painel. Chrome desconectado nesta sessão; publicação automatizada aguardando reconexão.
- 2026-12-16 — D-019: lote 3 aprovado e movido para `publishing/approved/`; calendário em `publishing/KIT-POSTAGEM-LOTE3.md` (12h, 18–31/12).
- 2026-12-16 — Lote 3 (6 vídeos de divulgação do kit) produzido, revisado (aprovado com ajustes, aplicados) e narrado em `workspace/media/narrado/l3-*`. Aguardando aprovação do usuário. Parecer: `reports/daily/2026-12-16-revisao-conteudos-lote3.md`.
- 2026-12-16 — D-018: kit ativo e testado na Kiwify e na Eduzz; links de checkout registrados. Hotmart em aprovação. Próximo: vídeos de divulgação do kit.
- 2026-12-16 — Produto cadastrado nas 3 plataformas pelo usuário (aguardando links de checkout).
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

## 2026-12-21 — Short de história "A mensagem das 23h47" (teste)
- Roteiro enviado pelo usuário → spec `workspace/scripts/historia-mensagem-23h47.json` → `scripts/render_historia.py` (cenário por tema, contador, legenda palavra a palavra, efeitos sintetizados, sem trilha).
- Saída: `workspace/media/historia/historia-mensagem-23h47.mp4` (73 s com voz Windows a 1,3x; alvo era 55 s). Aguarda avaliação do usuário. Ainda sem revisão do quality-reviewer; nada em approved/.
- 2026-12-21 — Short "A mensagem das 23h47" renderizado com a voz Mário (ElevenLabs, via interface; 65,6 s). Remotion instalado em `video-remotion/` para teste. Pendente: usuário avaliar; conferir plano/licença da voz; quality-reviewer antes de aprovação.

## 2026-12-21 — Short "A mensagem das 23h47" v2 (prompt do diretor, 12 cenas, 4 vozes)
- Render: `workspace/media/historia/historia-mensagem-23h47-v2.mp4` (1080x1920, 30 fps, 77,5 s; alvo 55–60 s). Renderizador `scripts/render_historia2.py`, spec `workspace/scripts/historia-mensagem-23h47-v2.json`.
- Vozes geradas pela interface do ElevenLabs (Multilingual v2): Mário (narrador e pensamento), Bruno (notificação), Luciana Cadar (mãe). 15 MP3 em `workspace/media/historia/_vozes/historia-mensagem-23h47-v2/`.
- API do ElevenLabs não libera vozes da biblioteca no plano Free (HTTP 402); por isso a geração é manual.
- Pendente: duração acima do alvo; entregáveis de texto (prompts de imagem, SFX, título, descrição, hashtags, capa, 2 aberturas A/B); revisão do quality-reviewer. Nada em approved/.
- 2026-12-21: usuário APROVOU o Short "A mensagem das 23h47" v2 como vídeo de referência da série. Copiado para `publishing/approved/` com ficha `.md`. Revisão do quality-reviewer não executada (aprovação direta do usuário). Próximo: 3 vídeos do dia no mesmo molde (aguardando roteiros do usuário).
- 2026-12-21: ficha do 23h47 v2 ajustada ao formato do publisher (agendar: sim, data_hora a definir pelo usuário). Aguardando os outros 2 vídeos.
- 2026-12-21: vídeos 2 e 3 renderizados (workspace/media/historia/historia-ligacao-no-caixa.mp4 71,1 s; historia-acordo-nao-coube.mp4 69,5 s). Fichas completas em publishing/drafts/2026-12-21-youtube-historia-*-02.md e -03.md. Pendente: decisão sobre duração, voz da narradora, quality-reviewer e aprovação do usuário.
- 2026-12-21: usuário APROVOU os vídeos 2 (ligação no caixa) e 3 (acordo que não coube). Movidos para publishing/approved/ com fichas no formato do publisher (agendar: sim, data_hora a definir pelo usuário). quality-reviewer não executada. Com o 23h47 v2, são os 3 vídeos do dia.
- 2026-12-21: vídeo 3 re-renderizado sem ruído de fundo (D-029) e arquivo em publishing/approved/ substituído. Ficha .md inalterada (status: approved).

## 2026-12-22 — Roteiro e copy (D-030, D-031)
- Criados `knowledge/copy/PLAYBOOK.md` e o agente `.claude/agents/roteirista-historias.md`.
- Roteiro das 09h de 23/12 pronto para renderizar (teste do agente): `publishing/drafts/2026-12-23-youtube-historia-quem-liga-mais-09h.md` + `workspace/scripts/historia-quem-liga-mais.json`. Revisão sem bloqueantes, ajustes aplicados (`reports/daily/2026-12-22-revisao-roteiro-09h.md`). Nada renderizado nem publicado; publicação depende de o usuário aprovar o vídeo.
- Pendente do usuário: escolher a identidade visual (atual ou nova, D-031).
- 2026-12-22 (sessão de publicação): vozes do "Quem liga mais" PAUSADAS a pedido do usuário (vai trocar o roteiro). 8 de 12 falas geradas no ElevenLabs (Mário, Multilingual v2) em `workspace/media/historia/_vozes/historia-quem-liga-mais/` (c00-f0, c01-f0, c02-f0, c02-f1, c03-f0, c04-f1, c05-f0, c06-f0); faltam c04-f0 (esposa, Luciana Cadar), c07-f0, c08-f0, c09-f0. Nada renderizado. Os arquivos são nomeados pela posição da cena: se o roteiro mudar, conferir texto e posição antes de reaproveitar.
- 2026-12-22 — Kit: PDF novo do usuário (`workspace/products/Kit-Negocie-Sem-Golpe-novo.pdf`, 33 p., original intocado). Correção aprovada pelo usuário: removido da p. 28 o item 3 com o texto provisório "[LINK DA CÓPIA NO GOOGLE PLANILHAS]". Planilha anexada ao PDF extraída (Planilha-Contas-em-Dia-e-Simulador.xlsx, 5 abas, substitui as 2 planilhas antigas). Entrega nova em `workspace/products/kit-novo-corrigido/` (PDF + xlsx + zip). Fatos e fontes iguais aos do guia revisado em 16/12. Trocado na Kiwify, Eduzz e Hotmart (D-032); módulos de exemplo da Kiwify excluídos. Hotmart aprovada (Vendas ativas). Pendente do usuário: compra de teste; verificação de documentos e selfie na Kiwify para liberar saques; campo "Página de vendas" da Kiwify ainda aponta para tiktok.com/@vitrin3inteligente (conta antiga).

## 2026-12-22 — Série da Rafa (D-033)
- 3 roteiros do usuário salvos como fichas `draft` (`publishing/drafts/2026-12-22-youtube-historia-rafa-*.md`). Agente `roteirista-historias` atualizado para a série.
- Pendências: fala da Neide e aviso de canal oficial no vídeo da tarde (ver "Conferência" na ficha); definir como produzir a massinha; roteiros de 23/12.
- O roteiro das 09h "quem liga mais" (23/12) fica como rascunho, fora da série.

## 2026-12-22 — Agente `video-editor` (D-034)
- Criado `.claude/agents/video-editor.md`. Teste a seco no vídeo da manhã da série da Rafa (nada renderizado, nenhuma voz gerada): parado por falta de JSON, visual de massinha que o renderizador não faz e vozes da Rafa/Neide não definidas. Aguarda decisão do usuário.
- **Alerta de licença:** a central de ajuda do ElevenLabs diz que o plano Free não inclui licença comercial (https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform, acesso 2026-12-22; visto no trecho da busca). Os Shorts que vendem o kit com essas vozes são uso comercial. Responde a pendência da D-024. Decisão do usuário pendente.

## 2026-12-22 — Três vídeos da série da Rafa renderizados
- `scripts/serie_rafa.py` (massinha 2D em código, custo zero). Manhã 25,6 s, tarde 18,7 s, noite 55,4 s.
- Manhã e noite em `publishing/approved/` com `agendar: nao`; tarde em `publishing/drafts/`.
- Pendente do usuário: ouvir a voz nova (Kokoro, no lugar do Mário) e liberar; decidir a fala da Neide no vídeo da tarde. quality-reviewer não executada.
- 2026-12-22 — Publicação série da Rafa (voz Kokoro liberada pelo usuário às 13h36 para estes 2): manhã 'Como consultar dívidas no CPF de graça' publicada ~13h40 no YouTube (https://youtube.com/shorts/4hMHqm27MgQ) e no TikTok @vitrin3inteligente1; noite 'O vazamento de R$ 165' programada para 22/12 17:00 no YouTube (https://youtube.com/shorts/J93aRpOdLy4) e no TikTok, horário escolhido pelo usuário. Fichas e .mp4 em publishing/published/. Tarde 'Pede por escrito' ainda em drafts.
