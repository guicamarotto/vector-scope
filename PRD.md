# PRD — Sistema de Busca Semântica (Local Lab)

## 1. Visão Geral

### Objetivo

Construir uma aplicação full stack de busca semântica que permita aos usuários encontrar documentos com base em significado, e não apenas correspondência de palavras-chave.

O sistema será executado localmente via Docker (WSL), simulando uma arquitetura de produção com separação de responsabilidades, processamento assíncrono e integração com modelos de machine learning.

---

## 2. Escopo

### Incluído

* Upload e armazenamento de documentos
* Indexação assíncrona com geração de embeddings
* Busca semântica baseada em similaridade vetorial
* Interface web para interação do usuário
* Cache e otimizações básicas
* Simulação de carga local

### Fora de escopo (por enquanto)

* Deploy em cloud
* Multi-tenant
* Autorização avançada (RBAC)
* Alta disponibilidade

---

## 3. Personas

### Usuário final

* Quer buscar documentos rapidamente
* Não conhece termos exatos
* Espera resultados relevantes

### Desenvolvedor (você)

* Quer demonstrar arquitetura de nível sênior
* Quer validar decisões de engenharia
* Quer ambiente reproduzível local

---

## 4. Requisitos Funcionais

### 4.1 Upload de documentos

* Usuário pode enviar texto ou arquivos simples
* Documento é persistido no banco
* Indexação ocorre de forma assíncrona

### 4.2 Indexação

* Sistema gera embedding do conteúdo
* Vetor é armazenado no banco
* Processo ocorre via fila (background)

### 4.3 Busca semântica

* Usuário insere query textual
* Sistema converte query em embedding
* Busca documentos similares
* Retorna lista ordenada por relevância

### 4.4 Visualização de resultados

* Lista paginada
* Exibição de título e trecho
* Score de relevância (opcional)

---

## 5. Requisitos Não Funcionais

### Performance

* Tempo de resposta < 300ms (com cache)
* Indexação assíncrona não bloqueante

### Escalabilidade (simulada)

* Arquitetura modular
* Serviços desacoplados

### Manutenibilidade

* Separação clara de camadas
* Código testável

### Reprodutibilidade

* Ambiente via Docker Compose

---

## 6. Arquitetura

### 6.1 Componentes

* API Backend
* Serviço de embeddings (ML)
* Serviço de busca
* Pipeline de indexação (async)
* Banco de dados (vetorial)
* Cache
* Frontend web

---

## 7. Backend

### Responsabilidades

* Expor endpoints REST
* Validar input
* Orquestrar serviços

### Principais módulos

* documents: persistência
* search: lógica de busca
* ml: embeddings
* services: regras de negócio

---

## 8. Machine Learning

### Função

* Converter texto em embeddings vetoriais

### Requisitos

* Modelo leve para execução local
* Carregamento único (singleton)

### Decisões

* Isolamento do serviço de ML
* Evitar acoplamento com ORM

---

## 9. Banco de Dados

### Tecnologia

* PostgreSQL com extensão vetorial

### Estrutura

documents:

* id
* title
* content
* created_at

embeddings:

* document_id
* vector

---

## 10. Processamento Assíncrono

### Ferramentas

* Worker
* Fila baseada em Redis

### Fluxo

1. Documento criado
2. Evento enviado para fila
3. Worker processa:

   * gera embedding
   * salva vetor

---

## 11. Cache

### Uso

* Cache de queries frequentes
* Cache de embeddings de busca

### Estratégia

* TTL curto
* Chave baseada na query

---

## 12. Frontend

### Stack

* React (ou Next.js)
* Consumo via API REST

---

### 12.1 Funcionalidades

#### Página de busca

* Input de texto
* Botão de busca
* Lista de resultados

#### Página de upload

* Formulário de envio
* Feedback de sucesso

#### Lista de resultados

* Título do documento
* Trecho do conteúdo
* Score (opcional)

---

### 12.2 Experiência do usuário

* Interface simples e rápida
* Feedback visual de loading
* Atualização dinâmica dos resultados

---

### 12.3 Estrutura de componentes

* SearchBar
* ResultsList
* ResultItem
* UploadForm

---

### 12.4 Estados principais

* idle
* loading
* success
* error

---

## 13. API Endpoints

### POST /documents/

* Cria documento
* Dispara indexação

### GET /search?q=

* Retorna resultados ordenados

---

## 14. Fluxos do Sistema

### 14.1 Indexação

1. Usuário envia documento
2. Backend salva
3. Task assíncrona é disparada
4. Embedding é gerado
5. Vetor é armazenado

---

### 14.2 Busca

1. Usuário envia query
2. Backend gera embedding
3. Consulta vetorial no banco
4. Resultados são retornados

---

## 15. Testes

### Unitários

* Serviços de embedding
* Serviços de busca

### Integração

* Pipeline completo (upload → busca)

### Performance

* Testes com volume de dados
* Medição de latência

---

## 16. Observabilidade (local)

* Logs estruturados
* Tempo de execução por etapa
* Cache hit/miss

---

## 17. Setup Local

### Requisitos

* Docker
* WSL

### Serviços

* API
* Worker
* Banco
* Redis

### Comando principal

* docker-compose up

---

## 18. Riscos

* Modelo ML pesado para máquina local
* Latência sem cache
* Crescimento do banco

---

## 19. Evoluções Futuras

* Busca híbrida (texto + vetor)
* Re-ranking com modelo mais avançado
* Interface mais rica
* Comparação entre motores de busca

---

## 20. Métricas de Sucesso

* Tempo de resposta
* Relevância percebida
* Taxa de uso da busca
* Cache hit rate

---

## 21. Diferenciais Técnicos

* Arquitetura modular
* Processamento assíncrono
* Integração real com ML
* Simulação de ambiente de produção local

---

## 22. Conclusão

Este projeto demonstra capacidade de:

* projetar sistemas escaláveis
* integrar machine learning em produção
* tomar decisões de engenharia conscientes
* estruturar aplicações modernas full stack
