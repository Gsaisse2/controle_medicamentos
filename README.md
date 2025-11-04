# Controle de Medicamentos

Repositório simples para gerenciar medicamentos (backend em Python + scripts auxiliares).

## O que tem aqui

- Código do backend em `backend/python/` com funções para: conectar ao banco, gerenciar medicamentos, movimentações e logs.
- Scripts de teste em `testes/` (exemplos de uso das funções).
- Exportações CSV em `backend/export/` (arquivos gerados localmente).

## Pré-requisitos

- Python 3.8+
- Biblioteca `mysql-connector-python` (ou `mysql-connector`) e `tabulate`.

Instale dependências (exemplo usando pip):

```powershell
python -m pip install -r requirements.txt
```

Se ainda não existir, crie um `requirements.txt` com pelo menos:

```
mysql-connector-python
tabulate
```

## Como configurar a senha do banco (sem deixá-la visível no código)

Escolha uma destas abordagens (recomendado):

1. Variável de ambiente (boa para automação/CI):

```powershell
# PowerShell (temporário para a sessão)
$env:DB_PASSWORD = 'sua_senha_aqui'

# Para tornar permanente, use as configurações de ambiente do Windows
```

2. Prompt seguro no runtime (usa `getpass` — senha não exibida enquanto o usuário digita):

Exemplo mínimo para `backend/python/db.py`:

```python
import os
import mysql.connector
from mysql.connector import Error
from getpass import getpass

def conectar():
    try:
        # tenta ler a senha da variável de ambiente; se não estiver setada, pede ao usuário sem eco
        password = os.environ.get('DB_PASSWORD') or getpass('Digite a senha do banco de dados: ')

        conexao = mysql.connector.connect(
            host='localhost',
            user='root',
            password=password,
            database='controle_medicamentos'
        )
        return conexao
    except Error as e:
        print('Erro na conexão:', e)
        return None
```

Observação: nunca deixe a senha em texto claro no arquivo (`password='sua_senha'`).

## Recomendações de versionamento

- Não versionar arquivos de export (CSV) gerados pelo sistema. Adicione ao `.gitignore`:

```
/backend/export/*.csv
```

## Como rodar os scripts de teste

Abra um terminal na raiz do projeto e execute, por exemplo:

```powershell
# executar teste de listar medicamentos
python .\testes\listar_medicamentos_teste.py
```

## Mensagem de commit sugerida

Curta (boa para um commit único com várias mudanças):

```
Refatora backend e adiciona exportação de logs/consulta
```

Mais detalhada (para pull request):

```
Refatora consultas/estoque/medicamentos; adiciona export CSV; organiza testes

- Refatorado `consultas.py`, `estoque.py`, `medicamentos.py` e `log_medicamentos.py`.
- Adicionados exemplos em `testes/` e arquivos export em `backend/export/`.
- Atenção: ajustar `db.py` para não manter senha em claro (usar variável de ambiente ou `getpass`).
```

## Próximos passos recomendados

- Remover senhas hardcoded de todos os arquivos e usar a abordagem acima.
- Adicionar `backend/export/*.csv` ao `.gitignore`.
- Criar um `requirements.txt` e um pequeno `README` mais detalhado se for público.

---

Se quiser, eu já atualizo `backend/python/db.py` para usar `getpass`/variável de ambiente e adiciono o `.gitignore` — quer que eu faça isso agora?
