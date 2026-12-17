# Smartx — LP RFID para indústria têxtil

Landing page da campanha Google Ads **04 "Têxtil"** da Smartx (palavra-chave principal: *rfid para indústria têxtil*).

URL final prevista: `https://lp.smartx.com.br/rfid-industria-textil` (o `vercel.json` já serve a página nesse caminho e na raiz).

## Estrutura

- `index.html` — página única, autocontida (HTML + CSS + JS inline). Sem dependência externa: a fonte Plus Jakarta Sans vai em `assets/fonts/`.
- `assets/` — imagens em WebP (fotos de produto e logos de clientes vindos do site smartx.com.br).
- `vercel.json` — hospedagem estática na Vercel.


## Desempenho (17/12/2026)

- Fonte **Plus Jakarta Sans** servida com a página (`assets/fonts/`, variável 400–800, latin e latin-ext; licença OFL), com `preload` e `@font-face` no início do `<style>`. Antes vinha do Google Fonts e bloqueava a renderização (~0,8 s).
- O topo não usa mais a animação de entrada: o H1 é o LCP e só aparecia depois do JavaScript. No Lighthouse mobile local (LP 3), FCP foi de 3,0 s para 1,3 s e LCP de 3,1 s para 2,0 s.
- Logo do header em `logo-smartx-preto-400.webp` (400×64); o original de 744px segue no JSON-LD.
- No WordPress (`lps.187-127-0-159.sslip.io`) o desempenho fica no vermelho por causa do servidor e dos plugins, não da página: Apache sem gzip/brotli e em HTTP/1.1, jQuery e `b2-suite/chat.js` no `<head>` sem `defer`, e GTM + 2 gtag + pixel da Meta carregados de imediato.

## Decisões do cliente

- Sem menu, sem botão flutuante de WhatsApp e sem formulário próprio.
- Logos (17/12/2026): só clientes de confecção e varejo de moda: Renner, Riachuelo, Havan, H&M, Nike, New Balance e Fila. Saíram os de outros setores (Alsco, ID Logistics, O Boticário, Samsung, Mercedes-Benz, Nissan, Globo, Embraer, LATAM, JBS, Electrolux, Continental, Swift); os arquivos continuam em `assets/clientes/`. Como 7 cartões não cobrem uma tela larga, a lista aparece duas vezes no HTML (a cópia com `aria-hidden`).
- Header e hero aprovados em 27/11/2026. O botão do header continua "Ver as soluções" (leva a `#solucoes`), por decisão registrada na revisão do padrão B2.

## Padrão B2 (igual nas 5 LPs da Smartx)

- **Header** no modelo da Safemine: barra branca fixa, filete âmbar→grafite no topo, logo preto, frase central com selo (some abaixo de 1024px) e botão "Ver as soluções" (decisão do cliente; leva a `#solucoes`). Sombra só depois de rolar. Sem menu.
- **Largura do conteúdo**: 1320px, com margens de 24px no celular e 40px no desktop (`--page` e `--gutter` no fim do CSS). Header, seções e rodapé usam a mesma largura.
- **CTAs** iguais nas 5: cantos de 12px, âmbar `#f5a40c` com texto grafite, ícone de 18px. Tamanhos: hero 56px (fonte 16px) · seções 52px (15px) · cards 44px (14px, branco com borda) · linha de tabela 36px (13px). Faixa âmbar usa o botão grafite. Bloco "CTAs" no fim do CSS (`--cta-*`).
- **Tipografia** igual nas 5: Plus Jakarta Sans; H1 56px · H2 44px · H3 de card 20px, de linha de produto 25px, de painel 32px · texto 16px · texto de apoio 17px · eyebrow 12px (15px no hero). Bloco "Tipografia" no fim do CSS.
- **Logo** do header leva a https://www.smartx.com.br/ (nova aba).
- **Rodapé** em uma linha a partir de 1300px (entre 1024 e 1299px quebra centralizado): © ano automático + link smartx.com.br · endereço · telefone (11) 5034-8111 e e-mail smartx@smartx.com.br (os do site, página Contato) · política de privacidade · "Desenvolvido por B2 Marketing Industrial".
- **CNPJ pendente**: não está no site da Smartx; entra no primeiro item do rodapé quando o cliente enviar.

## Direção visual (revisão de 30/11/2026, igual nas 5 LPs)

- **Hero** de ponta a ponta, colado no header, cantos arredondados só embaixo; 3 colunas (texto · visual · chat de 300px) com o texto mais largo; cabe na dobra de 900px.
- **Seções** em faixas retas (sem cartão), respiro de 96px (64px no celular), fundo alternado branco/cinza `#f5f5f3` entre as claras; cabeçalhos à esquerda.
- **Ordem** "produto primeiro": prova → linhas → tabela → dor → aplicações → como funciona → segmentos → diferenciais → faixa âmbar → FAQ → cotação.
- **Prova**: números soltos com divisórias + logos em cartões num carrossel. **Diferenciais**: título, texto e CTA à esquerda; cartão escuro "Fabricação própria" + 2×2.
- **Cotação** no padrão B2 4.1.4: fundo cinza, formulário à esquerda, texto + 3 selos à direita (no celular o texto vem antes).
- Ícones (44px, grafite com ícone âmbar), FAQ (860px, "+"/"−") e cartões claros (canto 16px) iguais nas 5.
- O bloco "DIREÇÃO VISUAL" fica no fim do CSS.

## Conversão (2 shortcodes + CTAs do plugin)

- **Chat**: coluna de 300px no hero, `<div id="shortcode-chat">[atendimento_chat id="default"]</div>`.
- **Formulário**: seção de cotação, `<div id="shortcode-cotacao">[atendimento_form id="default-form"]</div>`.
- Os dois espaços não têm caixa, título nem placeholder: só o shortcode, que o WordPress renderiza ao publicar.
- Todo CTA de conversão é `<button type="button" class="btn-slave-whats">`: o plugin de atendimento captura o clique.
- Sem WhatsApp (decisão do cliente). Toda seção entre o hero e o contato termina em CTA.

## Rastreamento (`data-cta`, para configurar no GTM/GA4)

`header-solucoes` (link do header, "Ver as soluções") · `aplicacoes-cta` · `solucoes-etiquetas` · `solucoes-conferencia` · `solucoes-inventario` · `solucoes-sistema` · `mesa-cta` · `segmentos-cta` · `processo-cta` · `diferenciais-cta` · `perguntas-cta` · `cotacao-cta` (botão "Falar com especialista" da cotação)

## Configuração (bloco `CONFIG` no `<script>` final)

- `gtmId`: ID do Google Tag Manager. Vazio = não carrega.
- `privacyUrl`: política de privacidade (já com a do site).
- Eventos no `dataLayer`: `cta_click` (com `cta_local` = `data-cta` e `produto`) e `faq_open`.

## Pendências

- Conferir os shortcodes do chat e do formulário no WordPress (hoje com os ids padrão `default` e `default-form`).
- ID do Google Tag Manager.
- Hex oficiais da marca (hoje: preto `#141414` + amarelo `#F6B21B`, tirados do logo).
- Fotos reais: tag pendurada, impressão/codificação, mesa de conferência (bancada), tela do sistema.

## Rodar localmente

```bash
npx serve .
```

## Deploy

- **Vercel**: hospedagem estática pelo `vercel.json`.
- **WordPress (branch `wp-build`)**: todo push na `main` roda o workflow `.github/workflows/build-wp.yml`, que executa `scripts/build-wp.py` e publica a saída na branch órfã `wp-build`, lida pelo plugin B2 LP Publisher. A saída tem o `index.html` na raiz, só os arquivos de `assets/` que a página usa, com caminhos absolutos (`/assets/...`), e `robots.txt` e `sitemap.xml`. O script falha se faltar algum arquivo referenciado.
- Para conferir localmente: `python3 scripts/build-wp.py` gera `dist/` (fora do Git) e lista os arquivos de `assets/` sem uso na página.
