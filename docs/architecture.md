# Arquitetura

Site estático multipágina. HTML permanece na raiz para preservar URLs públicas. Não há build obrigatório.

## CSS

A cascata foi preservada: arquivos agrupados sem reordenar links ou remover regras. A camada de fotografia editorial permanece disponível.

## JavaScript

`config.js` precede `main.js` e `indicadores.js`. A extração futura em módulos deve ser acompanhada de testes de regressão.

## Recursos

Imagens agrupadas por finalidade; binários preservados. Uma duplicata exata da capa foi consolidada. Relatórios históricos podem conter caminhos anteriores.

## Publicação

Diretivas de não indexação preservadas. Utilize o sitemap apenas após confirmar domínio real e revisar a política de indexação.

## Revisão antes do merge

- Conferir URLs e imagens.
- Testar menu mobile, Escape, foco e formulário.
- Comparar visual em desktop, tablet e celular.
- Verificar prévia da Vercel, se disponível.
