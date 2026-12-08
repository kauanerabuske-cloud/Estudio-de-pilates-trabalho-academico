# Arquitetura

Site estático multipágina. HTML permanece na raiz para preservar URLs públicas. Não há build obrigatório.

## CSS

- `css/main.css`: estilos compartilhados (fundamentos, componentes, layout, páginas e tema).
- `css/home.css`: ajustes específicos da capa, carregados apenas em `index.html`.

As quatro folhas compartilhadas foram consolidadas na ordem original. A página de conteúdos educativos carregava os ajustes da logo antes dos demais estilos; os seletores da logo usam `:where()` com escopo por classe do body, sem adicionar especificidade, para preservar essa exceção. As demais regras mantêm sua ordem. A antiga folha de fotografia editorial não estava referenciada e foi removida.

A organização interna usa comentários por responsabilidade e por camada histórica. Não foram removidas regras sobrepostas ou declarações `!important` de forma indiscriminada: uma limpeza semântica requer comparação visual e de estilos computados em todos os breakpoints.

## JavaScript

`config.js` precede `main.js` e `analytics.js` em todas as páginas. A configuração comercial, o código de interação e o módulo opcional de métricas permanecem separados. Os scripts foram renomeados sem alterar sua lógica.

## Recursos

Imagens agrupadas por finalidade, nomes técnicos em inglês, minúsculas e hífens. Imagens não referenciadas foram retiradas da árvore atual; as versões anteriores permanecem no histórico Git. A capa usa WebP com fallback PNG e mantém PNG para metadados sociais. O ícone de movimento é mantido como recurso de marca.

## Testes e publicação

Execute `python -m unittest discover -s tests -v` para validar referências locais e ordem de carregamento. Os relatórios em `tests/reports/` são históricos. Diretivas de não indexação foram preservadas; use `python scripts/generate-sitemap.py https://SEU-DOMINIO` apenas depois de confirmar o domínio real e rever a política de indexação.

Antes do merge, compare a página inicial e páginas internas em desktop, tablet e celular, especialmente Conteúdos educativos. Teste menu mobile, Escape, foco, FAQ, formulários e a prévia de hospedagem. A migração de header/footer para templates e a deduplicação semântica de CSS são etapas futuras, não requisitos do site estático atual.
