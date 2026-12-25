# Baixa todos os GIFs para dentro do APK. Nome que não existe recebe o mais parecido da mesma pasta.
import re, os, io, shutil, tarfile, difflib, urllib.request
repo='JahelCuadrado/ExerciseGymGifsDB'
dados=urllib.request.urlopen(f'https://github.com/{repo}/archive/refs/tags/v1.1.0.tar.gz').read()
tarfile.open(fileobj=io.BytesIO(dados)).extractall('tmpgifs')
raiz='tmpgifs/'+os.listdir('tmpgifs')[0]
existe=[os.path.relpath(os.path.join(d,f),raiz) for d,_,fs in os.walk(raiz) for f in fs if f.endswith('.gif')]
html=open('www/index.html',encoding='utf-8').read()
for nome in sorted(set(re.findall(r'''["']([a-z-]+/[a-z0-9()-]+\.gif)["']''',html))):
    origem=nome
    if nome not in existe:
        pasta=[e for e in existe if e.split('/')[0]==nome.split('/')[0]] or existe
        origem=difflib.get_close_matches(nome,pasta,1,0)[0]
        print('TROCADO:',nome,'->',origem)
    os.makedirs(os.path.dirname('www/gifs/'+nome),exist_ok=True)
    shutil.copy(os.path.join(raiz,origem),'www/gifs/'+nome)
for base in (f'https://cdn.jsdelivr.net/gh/{repo}@v1.1.0/', f'https://raw.githubusercontent.com/{repo}/main/'):
    html=html.replace(base,'gifs/')
open('www/index.html','w',encoding='utf-8').write(html)
