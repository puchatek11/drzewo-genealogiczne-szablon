"""Pilnuje agentów zespołu. Claude Code uruchamia go sam przed każdym narzędziem (.claude/settings.json).

1. Agent nie zapisze tabel w „dane” ani DZIENNIK.md. Łapie narzędzia do plików i zwykłe przekierowanie „>” w konsoli,
   ale nie program, który agent sam by napisał, więc zasada zostaje też w instrukcjach agentów.
2. Na 10 i na 3 kroki przed limitem (maxTurns z pliku agenta) przypomina o raporcie.

Głównej rozmowy nie dotyczy. Liczy wywołania narzędzi, więc przy kilku naraz przypomni trochę wcześniej.
"""
import json, os, re, sys, tempfile
from pathlib import Path


def odpowiedz(**pola):
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', **pola}}))
    sys.exit()


d = json.loads(sys.stdin.buffer.read().decode('utf-8'))
if not d.get('agent_id'):
    sys.exit()

DRZEWO = Path(__file__).resolve().parent.parent.parent
wej = d.get('tool_input') or {}
zakazane = False
if d.get('tool_name') in ('Write', 'Edit') and wej.get('file_path'):
    try:
        plik = Path(os.path.abspath(DRZEWO / wej['file_path'])).resolve().relative_to(DRZEWO).as_posix().lower()
        zakazane = plik.startswith('dane/') or plik == 'dziennik.md'
    except ValueError:  # plik poza folderem drzewa
        pass
elif wej.get('command'):
    zakazane = bool(re.search(r'>\s*["\']?([^\s"\'>|;&]*[\\/])?(dane[\\/][^\s"\'>|;&]+\.csv|DZIENNIK\.md)', str(wej['command']), re.I))
if zakazane:
    odpowiedz(permissionDecision='deny', permissionDecisionReason=
              'Agent nie zmienia tabel ani dziennika. Zapisz propozycję w folderze poczekalnia. Wpisuje manager, po zgodzie właściciela.')

agent = DRZEWO / '.claude' / 'agents' / (re.sub(r'\W', '', str(d.get('agent_type'))) + '.md')
m = agent.is_file() and re.search(r'^maxTurns:\s*(\d+)', agent.read_text(encoding='utf-8'), re.M)
if m:
    limit = int(m[1])
    licznik = Path(tempfile.gettempdir()) / 'drzewo_kroki' / re.sub(r'\W', '', d['agent_id'])
    licznik.parent.mkdir(exist_ok=True)
    with open(licznik, 'ab') as f:  # jeden bajt na krok, więc rozmiar pliku to liczba kroków
        f.write(b'.')
    zostalo = limit - licznik.stat().st_size % limit
    if zostalo in (10, 3):
        odpowiedz(additionalContext=
                  f'Zostało ok. {zostalo} z {limit} kroków. Zapisz teraz to, co masz, i przygotuj raport '
                  'ze stanem każdej sprawy: gotowe, zablokowane albo wyczerpane. Nowych wątków nie zaczynaj.')
