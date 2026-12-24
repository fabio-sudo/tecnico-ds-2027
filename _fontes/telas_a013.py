# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 13 de LOG (Visual Studio 2026, Excel e Bloco de Notas, 23 e 24/12/2026).

A exceção: o projeto Exemplo_NomeErrado foi aberto com "devenv /Run" e parou sozinho na linha 4. Os códigos e o .csproj:
cópias dos projetos da aula, abertas com "devenv /Edit". Ficam de fora as barras de título (iniciais das contas) e as abas.
A janela Propriedades com o arquivo selecionado não foi fotografada: desenho_propriedades() é um desenho, e diz isso na
própria figura. Os nomes dos campos vêm de None.BrowseObject.xaml (pt-BR), do Visual Studio instalado.
Uso: python telas_a013.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import telas_a004
from estilo import RAIZ
from figuras_a011 import F
from telas_a007 import FUNDO, marcar

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA = LOG / 'Aula_013'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'


def empilhar(*ims, vao=12):
    out = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims) + vao * (len(ims) - 1)), FUNDO)
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + vao
    return out


def ao_lado(*ims, vao=14):
    out = Image.new('RGB', (sum(i.width for i in ims) + vao * (len(ims) - 1), max(i.height for i in ims)), FUNDO)
    x = 0
    for i in ims:
        out.paste(i, (x, 0))
        x += i.width + vao
    return out


def desenho_propriedades():
    im = Image.new('RGB', (1000, 420), FUNDO)
    d = ImageDraw.Draw(im)
    d.text((24, 32), 'Propriedades', font=F(26, False), fill='#E6E6E6', anchor='lm')
    d.rectangle((0, 58, 1000, 104), fill='#383838')
    d.text((24, 81), 'elenco.csv', font=F(26), fill='white', anchor='lm')
    d.text((180, 81), 'Propriedades do Arquivo', font=F(24, False), fill='#D0D0D0', anchor='lm')
    y = 124
    for linha in ('Avançado', ('Copiar para Diretório de Saída', 'Copiar sempre'),
                  'Diversos', ('Nome do Arquivo', 'elenco.csv')):
        if isinstance(linha, str):
            d.rectangle((0, y, 1000, y + 44), fill='#2D2D30')
            d.text((24, y + 22), linha, font=F(25), fill='white', anchor='lm')
        else:
            d.text((56, y + 22), linha[0], font=F(24, False), fill='#E6E6E6', anchor='lm')
            d.text((560, y + 22), linha[1], font=F(24, linha[1] == 'Copiar sempre'), fill='white', anchor='lm')
            d.line((544, y, 544, y + 44), fill='#454545', width=2)
            if linha[1] == 'Copiar sempre':
                marca = (40, y, 860, y + 44, 1)
        y += 50
    marcar(im, [marca])
    d.text((24, 390), 'Desenho da janela Propriedades. No seu computador, ela pode ter mais linhas.', font=F(22, False), fill='#B8B8B8', anchor='lm')
    return im


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    exc, csv, proj, pac = P('exc'), P('csv_ed'), P('csproj_ed'), P('pacote_csproj')
    arvore = csv.crop((1620, 84, 1912, 312))
    saidas = {
        FERR / 'vs_21_arquivo_nao_encontrado.png': ao_lado(
            marcar(exc.crop((0, 186, 960, 488)), [(162, 68, 656, 92, 1), (172, 146, 905, 190, 2)]),
            marcar(exc.crop((1480, 228, 1800, 384)), [(55, 98, 165, 124, 3)])),
        FERR / 'vs_22_csv_no_projeto.png': ao_lado(csv.crop((42, 84, 640, 312)), marcar(arvore, [(58, 174, 170, 200, 1)])),
        FERR / 'vs_23_copiar_sempre_no_csproj.png': marcar(proj.crop((42, 84, 860, 480)), [(134, 250, 692, 294, 1)]),
        FERR / 'vs_24_pacote_no_csproj.png': marcar(pac.crop((42, 84, 860, 440)), [(136, 250, 764, 272, 1)]),
        FERR / 'desenho_vs_propriedades_copiar.png': desenho_propriedades(),
        AULA / 'img/csv_bloco_de_notas.png': P('bloco').crop((4, 56, 470, 408)),
        AULA / 'img/csv_excel.png': P('excel').crop((4, 314, 640, 652)),
        AULA / 'img/vs_separar_campos.png': telas_a004.recorte_codigo(P('separar_ed')),
        AULA / 'img/vs_passos_do_arquivo.png': telas_a004.recorte_codigo(P('passos_ed'), 712),
        AULA / 'img/vs_pacote_codigo.png': telas_a004.recorte_codigo(P('pacote_cs')),
        GI / 'vs_tempos_codigo.png': telas_a004.recorte_codigo(P('tempos_ed'), 731),
    }
    for destino, im in saidas.items():
        destino.parent.mkdir(parents=True, exist_ok=True)
        im.save(destino, optimize=True)
        print(destino.relative_to(LOG), im.size)


if __name__ == '__main__':
    main()
