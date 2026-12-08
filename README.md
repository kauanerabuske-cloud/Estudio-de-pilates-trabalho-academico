# Equilíbrio Ativo — Pilates e Funcional

Site institucional responsivo de um estúdio conceitual voltado à terceira idade, desenvolvido como projeto acadêmico. Não representa um estabelecimento em funcionamento.

## Tecnologias

HTML5, CSS3, JavaScript sem frameworks e Python (utilitários e validação). Não há build obrigatório nem dependências para executar o site.

## Executar localmente

```bash
git clone https://github.com/kauanerabuske-cloud/Estudio-de-pilates-trabalho-academico.git
cd Estudio-de-pilates-trabalho-academico
python -m http.server 8000
```

Acesse [http://localhost:8000](http://localhost:8000).

## Funcionalidades

- Navegação multipágina responsiva e acessível por teclado.
- Apresentação de modalidades, planos e conteúdos educativos.
- Formulários com validação e preparação de mensagem quando não há serviço de envio configurado.
- Configurações comerciais centralizadas e métricas opcionais com consentimento.
- Imagens de capa em WebP, com PNG como alternativa.

## Estrutura

```text
assets/
  icons/
  images/
    brand/
    hero/
    services/
    studio/
css/
  main.css
  home.css
js/
  config.js
  main.js
  analytics.js
scripts/
  generate-sitemap.py
tests/
  reports/
  test_site.py
docs/
  architecture.md
index.html
... páginas internas em português
```

## Configuração

`js/config.js` centraliza informações comerciais. Contatos reais e métricas permanecem desativados até serem configurados. O formulário não simula envio sem serviço configurado. Não adicione segredos ou dados pessoais ao JavaScript público.

## Validação

```bash
python -m unittest discover -s tests -v
```

A validação estática verifica referências internas, recursos e a ordem de CSS/JS. Os JSONs em `tests/reports/` são relatórios históricos, não resultados da versão atual. Antes de publicar, teste visualmente todas as páginas, navegação por teclado, formulários e a prévia de hospedagem. Consulte [arquitetura](docs/architecture.md).

## Autoria

Kauane Rabuske de Oliveira — desenvolvimento web e design de interface.
