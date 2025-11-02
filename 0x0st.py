import sys
import time
import random
import requests
from pathlib import Path

user_agents = [
    'mozilla/5.0 (windows nt 10.0; win64; x64) applewebkit/537.36 (khtml, like gecko) chrome/115.0 safari/537.36',
    'mozilla/5.0 (x11; linux x86_64) applewebkit/537.36 (khtml, like gecko) chrome/114.0 safari/537.36',
    'mozilla/5.0 (macintosh; intel mac os x 10_15_7) applewebkit/605.1.15 (khtml, like gecko) version/15.1 safari/605.1.15',
    'mozilla/5.0 (windows nt 10.0; wow64; rv:102.0) gecko/20100101 firefox/102.0',
    'mozilla/5.0 (linux; android 12; sm-g991b) applewebkit/537.36 (khtml, like gecko) chrome/105.0 mobile safari/537.36'
]

def upload_image(path, retries=3):
    url = 'https://0x0.st'
    path = Path(path)
    if not path.is_file():
        print('arquivo não encontrado')
        return

    for i in range(1, retries + 1):
        headers = {'user-agent': random.choice(user_agents)}
        try:
            with path.open('rb') as f:
                print(f'tentativa {i} de {retries}')
                r = requests.post(url, files={'file': f}, headers=headers, timeout=10)

            if r.status_code == 200:
                print('upload concluído:', r.text.strip())
                return r.text.strip()
            if r.status_code == 429:
                wait = 2 ** i
                print(f'rate limit, aguardando {wait}s...')
                time.sleep(wait)
                continue
            if r.status_code == 403:
                print('acesso negado (403)')
                return
            print(f'erro http {r.status_code}: {r.text}')
            return

        except requests.Timeout:
            print('timeout, tentando novamente...')
        except requests.RequestException as e:
            print('erro:', e)
            return

    print('falha após várias tentativas')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('uso: python 0x0st.py caminho/para/imagem')
        sys.exit(1)
    upload_image(sys.argv[1])
