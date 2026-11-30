# Smartx — LP RFID para indústria têxtil

Landing page da campanha Google Ads **04 "Têxtil"** da Smartx (palavra-chave principal: *rfid para indústria têxtil*).

URL final prevista: `https://lp.smartx.com.br/rfid-industria-textil` (o `vercel.json` já serve a página nesse caminho e na raiz).

## Estrutura

- `index.html` — página única, autocontida (HTML + CSS + JS inline). Dependência externa: Google Fonts (Sora + Inter).
- `assets/` — imagens em WebP (fotos de produto e logos de clientes vindos do site smartx.com.br).
- `vercel.json` — hospedagem estática na Vercel.

## Decisões do cliente

- Sem menu, sem botão flutuante de WhatsApp e sem formulário próprio.
- Header e hero aprovados em 27/11/2026. O botão do header continua "Ver as soluções" (leva a `#solucoes`), por decisão registrada na revisão do padrão B2.

## Conversão (padrão B2: 2 shortcodes + CTAs do plugin)

- **Chat**: no hero, coluna de 300px com o `<div id="shortcode-chat">`.
- **Formulário**: no bloco `#contato`, o `<div id="shortcode-cotacao">`.
- Slot vazio mostra o placeholder tracejado "Espaço reservado · Shortcode — …", que some sozinho quando o slot recebe conteúdo.
- Todo CTA de conversão é `<button type="button" class="btn-slave-whats">` (o plugin captura o clique). Toda seção entre o hero e o contato termina em CTA.
- Rodapé no padrão B2: copyright · endereço · política de privacidade · crédito da B2, com ano automático.

## Rastreamento (`data-cta`, para configurar no GTM/GA4)

`header-solucoes` (link) · `aplicacoes-cta` · `solucoes-etiquetas` · `solucoes-conferencia` · `solucoes-inventario` · `solucoes-sistema` · `mesa-cta` · `segmentos-cta` · `processo-cta` · `diferenciais-cta` · `perguntas-cta`

Bloco `CONFIG` no início do `<script>` final: `gtmId` (vazio = não carrega) e `privacyUrl`. Eventos no `dataLayer`: `cta_click` (com `cta_local` e `produto`) e `faq_open`.
- Números liberados: 500+ clientes, 10M+ tags, 99,9% de precisão. Payback e demais números da página têxtil do site ficam fora.

## Pendências

- Shortcodes do chat e do formulário.
- ID do Google Tag Manager.
- Hex oficiais da marca (hoje: preto `#141414` + amarelo `#F6B21B`, tirados do logo).
- Fotos reais: tag pendurada, impressão/codificação, mesa de conferência (bancada), tela do sistema.

## Rodar localmente

```bash
npx serve .
```
