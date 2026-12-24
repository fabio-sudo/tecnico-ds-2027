"""Aula 15: executa a demonstração do docente ("Um commit sobe") numa pasta temporária, com outra pasta no papel da nuvem.
Uso: python demonstracao_a015.py   -> grava dados/a015_demonstracao.json (respostas reais do Git, endereço trocado)."""
import json, os, shutil, subprocess, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parent
AULA = RAIZ.parent/'Planejamento_Tecnico_DS'/'04_Unidades_Curriculares_AULAS'/'01_Logica_de_Programacao'/'Aula_015'
t = Path(tempfile.mkdtemp(prefix='a015_demo_')); vazio = t/'vazio.cfg'; vazio.write_text('')
env = dict(os.environ, GIT_CONFIG_GLOBAL=str(vazio), GIT_TERMINAL_PROMPT='0')
p = t/'Exemplo_LerNivel'; shutil.copytree(AULA/'Codigo_Fonte'/'Exemplo_LerNivel', p, ignore=shutil.ignore_patterns('bin', 'obj'))
URL = 'https://github.com/SEU-USUARIO/demonstracao-da-nuvem.git'; nuvem = t/'nuvem.git'
passos = []
def git(*a, guarda=False):
    r = subprocess.run(['git', *a], cwd=p, env=env, capture_output=True, text=True, encoding='utf-8'); s = r.stdout + r.stderr
    assert r.returncode == 0, s
    for v in (str(nuvem), nuvem.as_posix()): s = s.replace(v, URL)
    if guarda: passos.append({'comando': 'git ' + ' '.join(a), 'saida': s.rstrip()})
subprocess.run(['git', 'init', '--bare', '-q', '-b', 'main', str(nuvem)], env=env, check=True)
git('init', '-q'); git('config', 'user.name', 'Docente'); git('config', 'user.email', 'docente@example.com')
subprocess.run(['dotnet', 'new', 'gitignore'], cwd=p, check=True, capture_output=True)
git('add', '.'); git('commit', '-q', '-m', 'Nível do jogo de 1 a 10')
git('remote', 'add', 'origin', str(nuvem)); git('branch', '-M', 'main'); git('push', '-u', 'origin', 'main')
f = p/'Program.cs'; c = f.read_text(encoding='utf-8-sig'); assert 'NivelMaximo = 10' in c and 'de 1 a 10: ' in c
f.write_text(c.replace('NivelMaximo = 10', 'NivelMaximo = 20').replace('de 1 a 10: ', 'de 1 a 20: '), encoding='utf-8-sig')
git('add', '.'); git('commit', '-q', '-m', 'Nível máximo passa a ser 20')
git('log', '--oneline', guarda=True); git('status', guarda=True); git('push', guarda=True); git('status', guarda=True)
(RAIZ/'dados'/'a015_demonstracao.json').write_text(json.dumps(passos, ensure_ascii=False, indent=1), encoding='utf-8')
for x in passos: print('>', x['comando']); print(x['saida'])
def soltar(f, q, e): os.chmod(q, 0o700); f(q)
shutil.rmtree(t, onerror=soltar)
