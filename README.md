# Equilíbrio Ativo — Pilates e Funcional

## Demonstração online

[**Acessar o site — estudio-equilibrio-ativo.vercel.app**](https://estudio-equilibrio-ativo.vercel.app/)

Versão demonstrativa hospedada na Vercel, exclusivamente para fins acadêmicos e de portfólio.

[![Captura da página inicial do Estúdio Equilíbrio Ativo](docs/screenshots/homepage.webp)](https://estudio-equilibrio-ativo.vercel.app/)

*Página inicial do site. Clique na imagem para acessar a demonstração.*

## Sobre o projeto

Este site foi desenvolvido como parte de um trabalho acadêmico da disciplina de Empreendedorismo, durante a graduação em Educação Física. A proposta da disciplina era criar uma empresa fictícia. A partir disso, desenvolvi um site institucional para o Equilíbrio Ativo, um estúdio conceitual de Pilates e treinamento funcional com foco na terceira idade.

O site foi criado exclusivamente para fins acadêmicos e de demonstração de desenvolvimento web. A empresa é fictícia e o site não será utilizado comercialmente. Por esse motivo, algumas informações, como preços, horários, contatos e serviços, podem não corresponder integralmente às demais informações do trabalho acadêmico, e nem todas as funcionalidades estão operacionais ou integradas a serviços reais. Não é possível realizar agendamentos reais pelo site.

## Tecnologias

HTML5, CSS3, JavaScript sem frameworks e Python (utilitários e validação). Não há build obrigatório nem dependências para executar o site.

## Executar localmente

```bash
git clone https://github.com/kauanerabuske-cloud/Estudio-de-pilates-trabalho-academico.git
cd Estudio-de-pilates-trabalho-academico
python -m http.server 8000
```

Acesse [http://localhost:8000](http://localhost:8000).

## Recursos demonstrados

- Navegação multipágina responsiva e acessível por teclado.
- Apresentação conceitual de modalidades, planos e conteúdos educativos.
- Interface de contato e agendamento, com validação local de formulários.
- Configuração centralizada e estrutura opcional para métricas, sem integração real ativa.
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

## Validação

```bash
python -m unittest discover -s tests -v
```

A validação estática verifica referências internas, recursos e a ordem de CSS/JS. Os JSONs em `tests/reports/` são relatórios históricos. Consulte [a documentação de arquitetura](docs/architecture.md) para conhecer as decisões técnicas do projeto.

## Autoria

Kauane Rabuske de Oliveira — desenvolvimento web e design de interface.
