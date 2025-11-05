# Relatório do Projeto - Task Manager

## 1. Descrição do Projeto e Escopo Inicial

**Nome do Projeto:** Task Manager  
**Objetivo:** Desenvolver um sistema web básico para gerenciamento de tarefas, aplicando práticas de Engenharia de Software e metodologia ágil.

**Escopo inicial:**
- CRUD de tarefas (Create, Read, Update, Delete)
- API REST em Python utilizando Flask
- Armazenamento em memória (InMemory Repository)
- Testes automatizados com pytest
- Integração contínua (CI) via GitHub Actions
- Gestão de tarefas do projeto usando Kanban no GitHub Projects

**Funcionalidades principais:**
1. Criar tarefas com título e descrição
2. Listar todas as tarefas
3. Atualizar tarefas
4. Remover tarefas
5. Testes unitários e de integração
6. Pipeline de CI rodando testes automaticamente

---

## 2. Metodologia Ágil Utilizada

- **Metodologia:** Híbrido Kanban + Sprints curtas
- **Kanban:** Fluxo visual das tarefas com colunas: **To Do**, **In Progress**, **Done**
- **Sprints curtas:** Planejamento semanal
- **Daily:** Reuniões rápidas de acompanhamento
- **Revisão de Sprint:** Avaliação do progresso, retrospectiva e adaptação do backlog

**Benefícios:**
- Maior visibilidade do progresso
- Facilita a priorização de tarefas
- Permite entregas incrementais e feedback contínuo

---

## 3. Importância da Modelagem na Engenharia de Software

A modelagem auxilia na:
- Comunicação clara entre equipe técnica e stakeholders
- Antecipação de problemas de design
- Documentação para futuras manutenções
- Facilitação da divisão de tarefas e planejamento ágil

**Diagramas utilizados:**
- Diagrama de Casos de Uso
- Diagrama de Classes

---

## 4. Diagramas UML

### 4.1 Diagrama de Casos de Uso
```plantuml
@startuml
actor "Usuário" as User
rectangle "Task Manager" {
  User --> (Criar Tarefa)
  User --> (Listar Tarefas)
  User --> (Atualizar Tarefa)
  User --> (Remover Tarefa)
}
@enduml

@startuml
class Task {
  - id: int
  - title: str
  - description: str
  - completed: bool
  - due_date: Optional[str]
  - created_at: str
  + __init__()
}

class InMemoryTaskRepository {
  - _tasks: dict
  - _next_id: int
  + create(title, description, due_date) : Task
  + list() : list
  + get(id) : Task
  + update(id, **kwargs) : Task
  + delete(id) : bool
}

InMemoryTaskRepository "1" -- "*" Task
@enduml
S