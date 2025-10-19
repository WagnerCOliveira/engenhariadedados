
Tabela de conteúdos
---
<!--ts-->   
   * [Tecnologias](#🛠-tecnologias-utilizadas)
   * [Criação Virtualenv](#criação-virtualenv)
   * [Instalação Pacotes](#instalação-de-pacotes)
   * [Acessando Virtualenv](#acessando-virtualenv---wsl-linux)
   * [Componentes](#componentes)
     * [consumer](#consumer)
     * [Producer](#producer)
     * [Persiste](#persiste)
   * [Referências](#referências)
   * [Contribuição](#contribuidor)
   * [Autor](#autor)
   * [Licença](#licença)
<!--te-->


Tecnologias Utilizadas
---
As seguintes ferramentas foram usadas na construção do projeto:

- [Python 3.13](https://docs.python.org/pt-br/3/)


### Criação Virtualenv


~~~bash
python3 -m venv .venv
~~~


### Acessando Virtualenv - WSL, Linux



~~~bash
source .venv/bin/activate
~~~

### Acessando Virtualenv - Windows


~~~bash
.venv/Scripts/activate.bat
~~~


### Instalação de Pacotes


~~~bash
python -m pip install -r requirements.txt
~~~


Componentes
===

### Consumer

Consumer (consumer.py): É a aplicação que lê (processa) os dados de um tópico no Kafka. Pense nele como o destino da informação.

### Producer

Producer (producer.py): É a aplicação que envia dados (eventos/mensagens) para um tópico (fila de mensagens) no Kafka. Pense nele como a fonte da informação.

### Persiste

Persisitencia (persiste.py): É a aplicação que envia os dados para o banco de dados postgresql.


Referências
===

- [Python Documentação](https://docs.python.org/pt-br/3/)
- [Pandas Documentação](https://pandas.pydata.org/docs/)


Contribuidor
===

- Wagner Oliveira
- Rommel Sousa

Autor
===

- Wagner Oliveira
- Rommel Sousa

Licença
===

- [GNU General Public License (GPL)](https://www.gnu.org/licenses/gpl-3.0.html)