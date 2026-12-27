# Build a Python AI assistant

These five lessons build a command-line assistant, starting with a single API request and adding conversation history, roles, local tools, and questions about text files. To try the complete example, start with [Day 5](Day5_Acessfiles/assistant_project.py).

## Run the assistant on Windows

Open PowerShell in the project root, where `requirements.txt` lives. If you already have a `myenv` virtual environment, skip the first command.

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The project uses the OpenAI Python SDK to call NVIDIA and `python-dotenv` to load settings. Create or update `.env` in the project root. Replace the placeholder with your NVIDIA API key and choose a model available to your account.

```dotenv
NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1
NVIDIA_API_KEY=your_nvidia_api_key
NVIDIA_MODEL_NAME=nvidia/nemotron-3.5-lightning-30b-a3b
```

**Keep your key private.** Add `.env` to `.gitignore` before staging files with Git.

Run these commands in the same PowerShell session. The assistant looks for documents relative to the current directory, so start it inside `Day5_Acessfiles`.

```powershell
Set-Location .\Day5_Acessfiles
python .\check_nvidia.py
python .\assistant_project.py
```

The first script sends a short test prompt. The second opens a menu. Choose **1** for Teacher, **2** for Python Expert, **3** for Travel Guide, **4** for Motivational Coach, or **5** for Interviewer.

## Try a conversation

Choose **2** and enter these lines one at a time at the assistant prompt.

```text
What is a Python dictionary?
Show me a shorter example.
roll dice
ask projects.txt Which database does the project use?
quit
```

The second question uses the earlier chat history. The dice roll runs locally. For the document question, check the reply against [projects.txt](Day5_Acessfiles/Data/projects.txt). The Smart Library System uses **SQLite**.

## Command guide

| Input | What happens |
| --- | --- |
| `time` | Shows the computer's local date and time. |
| `roll dice` | Returns a random number from 1 to 6. |
| `generate password` | Generates a 12-character password locally and prints it in the terminal. |
| `summarize projects.txt` | Requests a summary of the file. |
| `explain data.txt` | Requests an explanation of the file. |
| `ask projects.txt Who is the project manager?` | Asks the model to answer using only the document. |
| `quit` | Ends the session and clears the in-memory conversation. |

Put your own text files in [Data](Day5_Acessfiles/Data/). For `ask`, use a filename without spaces and include a question. See [questions.txt](Day5_Acessfiles/Data/questions.txt) for more prompts.

**Document privacy** — Each file command sends the entire file to the configured model provider. Use files you have permission to share. Each request is independent, so repeat the filename and question for follow-ups. File responses and local tool results stay out of the ordinary chat history.

## Follow the lessons

| Lesson | Entry point | What to explore |
| --- | --- | --- |
| 1 | [hello_nvidea.py](Day1_AI_assistant/hello_nvidea.py) and [assistant_nvidea.py](Day1_AI_assistant/assistant_nvidea.py) | Send one prompt, then try interactive chat. |
| 2 | [Memory_nvidea_CH.py](Day2_memory/Memory_nvidea_CH.py) | Inspect the user and assistant messages after each turn. |
| 3 | [prompt_Userselect.py](Day3_PromptEngg/prompt_Userselect.py) | Compare answers to the same question under different roles. |
| 4 | [assistant_updated.py](Day4_AITool/assistant_updated.py) | Trace how the tool manager matches keywords to Python functions. |
| 5 | [assistant_project.py](Day5_Acessfiles/assistant_project.py) | Combine chat, tools, and document questions. |

Some earlier examples, including [hello.py](Day1_AI_assistant/hello.py), read `BASE_URL`, `API_KEY`, and `MODEL_NAME`. Set those separately in `.env` if you run those scripts.

## Troubleshooting

- **Missing settings** — Check the three NVIDIA variable names and confirm the file is named `.env` in the project root.
- **Timeout** — Run `python .\check_nvidia.py` from Day 5. If the connection succeeds but the response stalls, retry later or test another model available to your account.
- **File not found** — Check the working directory and filename. On case-sensitive systems, the script's `data/` path must match the folder's spelling, `Data/`.
- **Unexpected tool response** — The [tool manager](Day5_Acessfiles/tool_manager.py) matches substrings. For example, a question containing `runtime` can trigger the clock because it contains `time`.
