# Equilíbrio Ativo — Pilates e Funcional

Site institucional responsivo de um estúdio conceitual voltado à terceira idade, desenvolvido como projeto acadêmico. Não representa um estabelecimento em funcionamento.

## Tecnologias

HTML5, CSS3, JavaScript sem frameworks e Python para geração opcional de sitemap.

## Executar localmente

```bash
git clone https://github.com/kauanerabuske-cloud/Estudio-de-pilates-trabalho-academico.git
cd Estudio-de-pilates-trabalho-academico
python -m http.server 8000
```

Acesse http://localhost:8000. Não é necessário instalar dependências para o site.

## Estrutura

- HTML na raiz: páginas e rotas públicas estáveis.
- `assets/`: imagens, logotipos e ícones.
- `css/`: base, temas, componentes e estilos específicos.
- `js/`: configuração, interações e indicadores opcionais.
- `scripts/`: utilitários de manutenção.
- `tests/reports/`: relatórios históricos, não uma suíte executável.

## Configuração

`js/config.js` centraliza informações comerciais. Contatos reais e métricas permanecem desativados até serem configurados. O formulário não simula envio sem serviço configurado.

## Validação

Revise navegação, imagens, menu por teclado, formulário e responsividade antes de publicar. Consulte [arquitetura](docs/architecture.md).
