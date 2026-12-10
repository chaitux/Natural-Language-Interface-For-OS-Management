# Natural Language Interface for OS Management

Type plain-English requests such as "list files in current directory" or
"terminate running process notepad" and the app turns them into Windows shell
commands, checks them against a safety filter, runs them and shows the output.
It works from the terminal or from a small Flask web page.

## How it works

1. **Parse** (`nlp_layer.py`): known phrases map straight to commands through a
   lookup table, with file, folder and process names pulled from the sentence.
   Anything not in the table goes to the `google/flan-t5-small` model, which is
   asked to produce a Windows command. If a request needs a file or process
   name and none is given, nothing is run.
2. **Validate** (`validator.py`): only the command shapes in the table below
   can run. File names must end in `.txt`, `.doc` or `.pdf`, folders must be
   Desktop, Documents or Downloads, and only `notepad.exe` or `calc.exe` can be
   killed. Everything else, including model output that does not match, is
   rejected.
3. **Execute** (`executor.py`): runs the command with `subprocess` and returns a
   readable result; `cd` is handled in-process so the directory change sticks
   between commands.
4. **Log** (`logger.py`): every request is appended to `command_log.txt` in the
   project folder, which the web page also displays.

## Supported phrases

| You type | Command run |
|----------|-------------|
| list files in current directory | `dir` |
| list files in Documents | `dir %USERPROFILE%\Documents` |
| disk space | `dir C:\` (reports free bytes) |
| create file notes.txt | `type nul > notes.txt` |
| delete file notes.txt | `del notes.txt` |
| move to Downloads | `cd %USERPROFILE%\Downloads` |
| move file notes.txt to Desktop | `move notes.txt %USERPROFILE%\Desktop` |
| show processes | `dir C:\Windows\System32\*.exe` |
| terminate running process notepad | `taskkill /IM notepad.exe /F` |
| show system information | `ver` |

## Setup

Windows only (the commands are `cmd.exe` commands).

```bash
git clone https://github.com/chaitux/Natural-Language-Interface-For-OS-Management.git
cd Natural-Language-Interface-For-OS-Management
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

The first run downloads the flan-t5-small model (about 300 MB).

## Run

Terminal:

```bash
python main.py
```

Web page (http://127.0.0.1:5000):

```bash
python app.py
```

## Security

This app runs shell commands from user input. The web server only listens on
`127.0.0.1`, so it is reachable from your own machine only.
