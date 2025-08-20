# Git Config Checker

Um utilitário simples em Python para verificar e configurar automaticamente as credenciais globais do Git no seu sistema.

---

## Descrição

Este script interativo verifica se o Git está instalado na máquina e se as credenciais globais (`user.name` e `user.email`) estão configuradas corretamente. Caso contrário, ele atualiza as credenciais de forma automatizada.

É útil para ambientes de desenvolvimento, máquinas recém-configuradas ou automatização de ambientes de trabalho.

---

## Funcionalidades

- Verifica se o Git está instalado
- Recupera as credenciais globais do Git
- Compara com as credenciais desejadas
- Atualiza as credenciais, se necessário