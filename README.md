# 🌱 NutrIA
### Seu próximo prato começa com o que você já tem.

**Gastronomia inteligente, criatividade e informação nutricional.**

A NutrIA é uma aplicação web que utiliza inteligência artificial para transformar os ingredientes disponíveis na cozinha em sugestões de receitas práticas, acompanhadas de informações nutricionais por porção.

A proposta é unir tecnologia, alimentação e praticidade, ajudando as pessoas a descobrirem novas possibilidades com os alimentos que já possuem.

<p align="center">

  **Transforme ingredientes em possibilidades.**

</p>

---

## ✨ Sobre o projeto

Quantas vezes abrimos a geladeira, encontramos vários ingredientes e não sabemos o que preparar?

A NutrIA nasceu para solucionar esse problema.

A aplicação permite que o usuário informe os alimentos disponíveis e receba uma sugestão de receita criada por inteligência artificial, priorizando os ingredientes informados.

Mais do que gerar receitas, o projeto busca oferecer uma experiência acolhedora, simples e confiável, conectando criatividade gastronômica com dados nutricionais estruturados.

## 🎯 Objetivo

Desenvolver um assistente inteligente de alimentação capaz de:

- Criar receitas a partir dos ingredientes disponíveis.
- Priorizar os alimentos informados pelo usuário.
- Apresentar quantidades e modo de preparo.
- Calcular informações nutricionais por porção.
- Informar calorias, proteínas, carboidratos, gorduras e fibras.
- Sugerir substituições de ingredientes.
- Oferecer uma experiência amigável e sem julgamentos.

## 🧠 Como funciona a inteligência da NutrIA?

A arquitetura separa a geração criativa da responsabilidade pelos cálculos nutricionais.

O fluxo funciona em etapas:

1. **Entrada:** o usuário informa os ingredientes disponíveis.
2. **Geração:** o agente de IA utiliza o Gemini para estruturar uma sugestão de receita.
3. **Validação:** a resposta é verificada para garantir o formato esperado e a existência dos ingredientes na base.
4. **Cálculo:** o motor nutricional calcula os valores com base nos dados cadastrados.
5. **Resultado:** a aplicação apresenta a receita, o preparo e as informações nutricionais por porção.

### Um princípio fundamental

A IA não é responsável por inventar valores nutricionais.

Os cálculos são realizados pelo motor Python, utilizando uma base estruturada de alimentos. Quando faltam informações confiáveis, o sistema identifica o cálculo como incompleto e não apresenta valores nutricionais como se fossem precisos.

Essa separação entre geração por IA e cálculo determinístico é um dos principais critérios de confiabilidade do projeto.

## 🍽️ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| Receitas inteligentes | Criação de receitas com os ingredientes disponíveis. |
| Informações nutricionais | Cálculo de calorias e macronutrientes por porção. |
| Substituições | Sugestões de alternativas para ingredientes. |
| Validação | Verificação dos ingredientes e da estrutura das respostas. |
| Experiência visual | Interface desenvolvida com foco em clareza, acolhimento e facilidade de uso. |

## 🛠️ Tecnologias utilizadas

- **Python:** lógica da aplicação e processamento dos dados.
- **Streamlit:** construção da interface web.
- **Google Gemini API:** geração inteligente de receitas.
- **Pandas/CSV:** organização e consulta dos dados nutricionais.
- **JSON:** estruturação das respostas e receitas.
- **Unittest:** testes automatizados.
- **Antigravity:** ambiente de desenvolvimento assistido por IA.

## 🧮 Base nutricional

A NutrIA utiliza uma base estruturada de alimentos com referências da Tabela Brasileira de Composição de Alimentos (TACO), 4ª edição, e dados do IBGE para o iogurte natural.

Os dados contemplam:

- Energia (kcal).
- Proteínas.
- Carboidratos.
- Gorduras.
- Fibras.

O cálculo considera a quantidade utilizada de cada ingrediente, sua unidade de referência e o número de porções da receita.

## 🏗️ Estrutura do projeto

```text
NutrIA/
│
├── data/
│   ├── tabela-nutricional.csv
│   └── README.md
│
├── docs/
│   ├── conceito.md
│   ├── fluxo-usuario.md
│   ├── personalidade.md
│   ├── prompt-nutria.md
│   └── regras.md
│
├── recipes/
│   └── receitas-base.json
│
├── src/
│   ├── app.py
│   ├── ai_agent.py
│   ├── calculator.py
│   ├── validator.py
│   ├── test_agent.py
│   └── test_calculator.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Brena25/NutrIA.git
```

### 2. Entre na pasta

```bash
cd NutrIA
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente:

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure a API do Gemini

Crie sua chave em:

https://aistudio.google.com/

Configure a variável de ambiente no Git Bash:

```bash
export GEMINI_API_KEY="SUA_CHAVE_AQUI"
```

Não compartilhe sua chave de API nem a publique no repositório.

### 6. Execute a aplicação

```bash
streamlit run src/app.py
```

A aplicação será disponibilizada localmente pelo Streamlit.

## 🧪 Testes

O projeto possui testes automatizados para verificar a lógica de cálculo nutricional e a validação das respostas do agente.

Para executar:

```bash
python -m unittest discover -s src -p "test_*.py"
```

A suíte de testes contempla cenários como:

- Cálculo nutricional de ingredientes.
- Conversão de unidades.
- Divisão dos nutrientes por porção.
- Identificação de alimentos inexistentes.
- Validação do formato das respostas da IA.
- Tratamento de dados incompletos.

**Resultado registrado durante o desenvolvimento: 16 testes aprovados.**

## 💚 Princípios do produto

A NutrIA foi concebida com alguns princípios fundamentais:

- **Acolhimento:** alimentação sem culpa, julgamentos ou cobranças.
- **Praticidade:** aproveitar o que já existe na cozinha.
- **Confiabilidade:** não apresentar dados nutricionais inventados.
- **Transparência:** identificar quando não existem informações suficientes.
- **Simplicidade:** transformar uma necessidade cotidiana em uma experiência fácil de utilizar.

## ⚠️ Limitações e responsabilidade

A NutrIA é um projeto experimental e informativo.

As informações nutricionais dependem da qualidade e abrangência da base cadastrada, não substituindo avaliação profissional.

A aplicação não realiza diagnósticos, não prescreve dietas clínicas e não substitui nutricionistas ou outros profissionais de saúde.

## 🔭 Próximos passos

- Ampliar e revisar a base nutricional.
- Evoluir a validação dos dados e das receitas.
- Expandir as possibilidades de personalização.
- Aprimorar a experiência de interação com o agente.
- Evoluir a aplicação a partir de testes e feedbacks.

---

## 👩‍💻 Sobre o desenvolvimento

A NutrIA é um projeto independente que explora a integração entre Product Design, inteligência artificial e desenvolvimento de produtos digitais.

O processo envolve definição de regras de negócio, estruturação da experiência, organização dos dados, engenharia de prompts, validação de respostas e desenvolvimento da aplicação.

**Desenvolvido por Brena Silva.**

[GitHub](https://github.com/Brena25) · [LinkedIn](https://www.linkedin.com/in/brenasilva-/) · [Portfólio](https://bit.ly/brenasilva)

---

<p align="center">

  🌱 **NutrIA — Mais possibilidades para o que você já tem.**

</p>
