# -*- coding: utf-8 -*-
"""Imagens da Aula 5 de Programação Back-End: os diagramas (.drawio para PNG) e o passo a passo da caixa de classe no draw.io.

As telas são reais: o Microsoft Edge instalado, sem janela, abre o arquivo de início da AT03 e executa cada passo do roteiro.
Precisa de internet. Uso: python capturas_be_a005.py [diagramas] [telas]   (sem argumentos, faz os dois)
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import TimeoutError, sync_playwright

import capturas_drawio as cd
import codigo_be_a005 as c
from drawio_be_a005 import ALUNO, GAB

IMG, IMG_AT, IMG_GAB = c.AULA / 'img', c.AULA / 'Atividades' / 'img', c.DOC / 'Gabaritos' / 'img'
DIAGRAMAS = {
    ALUNO / 'Pecas_Diagrama_de_Classes.drawio': IMG / 'pecas.png',
    ALUNO / 'AT01_Festival.drawio': IMG / 'diagrama_festival.png',
    ALUNO / 'AT03_QuadroDeMissoes.drawio': IMG_AT / 'at03_inicio.png',
    ALUNO / 'AT04_FaseDoChefe_para_conferir.drawio': IMG_AT / 'at04_para_conferir.png',
    ALUNO / 'AT05_Oficina.drawio': IMG_AT / 'at05_inicio.png',
    ALUNO / 'AT06_ReservaDaQuadra.drawio': IMG_AT / 'at06_reserva_da_quadra.png',
    ALUNO / 'AT07_Oficina_apoio.drawio': IMG_AT / 'at07_apoio.png',
    GAB / 'AT02_GolEJogador_solucao.drawio': IMG_GAB / 'at02_solucao.png',
    GAB / 'AT03_QuadroDeMissoes_solucao.drawio': IMG_GAB / 'at03_solucao.png',
    GAB / 'AT04_FaseDoChefe_solucao.drawio': IMG_GAB / 'at04_solucao.png',
    GAB / 'AT05_Oficina_solucao.drawio': GAB / 'AT05_Oficina_solucao.png',
    c.BUILD.parent / 'biblioteca_a005.drawio': IMG / 'diagrama_biblioteca.png',
}


def um_diagrama(par):
    origem, destino = par
    destino.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        pg = nav.new_context(viewport={'width': 1150, 'height': 1050}, device_scale_factor=2, locale='pt-BR').new_page()
        pg.goto(cd.VIEWER + cd.hash_r(origem), wait_until='networkidle', timeout=90000)
        pg.wait_for_timeout(1200)
        pg.screenshot(path=destino)
        nav.close()
    cd.recortar(destino)
    return destino


class Editor:
    """O draw.io aberto num arquivo de início, com os gestos do roteiro do aluno."""

    def __init__(self, pg, arquivo):
        self.pg = pg
        pg.goto(cd.EDITOR + cd.hash_r(arquivo), wait_until='networkidle', timeout=90000)
        pg.wait_for_timeout(1500)
        cd.fechar_aviso(pg)
        aviso = pg.get_by_text('Adicione o draw.io ao seu assistente de IA')
        try:    # a faixa de propaganda aparece depois, embaixo: fecha no x
            aviso.first.wait_for(timeout=6000)
            pg.wait_for_timeout(800)
            pg.mouse.click(835, 746)
        except TimeoutError:
            pass
        pg.wait_for_timeout(800)

    def onde(self, texto, ordem=-1):
        """O retângulo (x, y, largura, altura) do texto na página."""
        r = self.pg.evaluate("""t => Array.from(document.querySelectorAll('svg foreignObject div'))
            .filter(e => e.innerText.trim() === t && e.children.length === 0 || e.innerText.trim() === t && e.querySelector('br') === null)
            .map(e => { const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; }).filter(b => b[1] > 60 && b[3] < 60)""", texto)
        unicos = []
        for b in r:
            if not any(abs(b[0] - u[0]) < 60 and abs(b[1] - u[1]) < 8 for u in unicos):
                unicos.append(b)
        return unicos[ordem]

    def meio(self, texto, ordem=-1):
        x, y, w, h = self.onde(texto, ordem)
        return x + w / 2, y + h / 2

    def duplo(self, texto, ordem=-1):
        self.pg.mouse.dblclick(*self.meio(texto, ordem))
        self.pg.wait_for_timeout(350)

    def digita(self, texto):
        self.pg.keyboard.type(texto)
        self.pg.keyboard.press('Enter')
        self.pg.wait_for_timeout(250)

    def linhas(self, atual, novas, ordem=-1, foto=None):
        """Troca a linha atual pela primeira nova; as outras nascem com Ctrl+Enter e são escritas com F2."""
        self.duplo(atual, ordem)
        self.digita(novas[0])
        for i, nova in enumerate(novas[1:]):
            self.pg.keyboard.press('Control+Enter')
            self.pg.wait_for_timeout(300)
            if foto and i == 0:
                foto()
            self.pg.keyboard.press('F2')
            self.pg.wait_for_timeout(250)
            self.digita(nova)

    def solta(self):
        self.pg.keyboard.press('Escape')
        self.pg.mouse.click(640, 700)
        self.pg.wait_for_timeout(300)

    def arrasta(self, de, ate, antes_de_soltar=None):
        self.pg.mouse.move(*de)
        self.pg.mouse.down()
        for k in range(1, 21):
            self.pg.mouse.move(de[0] + (ate[0] - de[0]) * k / 20, de[1] + (ate[1] - de[1]) * k / 20)
            self.pg.wait_for_timeout(15)
        self.pg.wait_for_timeout(300)
        if antes_de_soltar:
            antes_de_soltar()
        self.pg.mouse.up()
        self.pg.wait_for_timeout(400)


# As linhas da Missao e da lista são a resposta da Parte B da AT03: nas telas do aluno, elas aparecem cobertas.
RESPOSTAS_B = [(65, 184, 130), (65, 221, 190), (65, 258, 230), (65, 306, 385), (65, 344, 85), (65, 381, 105), (65, 418, 238),
               (65, 632, 92), (65, 669, 133), (65, 706, 89)]


def cobrir(arq):
    from PIL import Image, ImageDraw
    im = Image.open(arq).convert('RGB')
    d = ImageDraw.Draw(im)
    for x, y, w in RESPOSTAS_B:
        d.rectangle((x - 3, y - 15, x + w + 3, y + 15), fill='white')
        d.rounded_rectangle((x, y - 9, x + w, y + 9), 9, fill='#CBD3DE')
    im.save(arq, optimize=True)


def telas():
    """O roteiro da AT03, do começo ao fim, com uma tela por passo novo."""
    esperado = c.ler(c.AT03)
    P, M, L = esperado['Personagem'], esperado['Missao'], esperado['StatusDaMissao']
    PROVAS = c.BUILD
    IMG_AT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        pg = nav.new_context(viewport={'width': 1366, 'height': 768}, device_scale_factor=cd.ESCALA, locale='pt-BR').new_page()
        ed = Editor(pg, ALUNO / 'AT03_QuadroDeMissoes.drawio')

        def foto(nome, marcas=(), corte=None, pasta=IMG_AT):
            arq = pasta / f'tela_{nome}.png'
            pg.screenshot(path=arq)
            cd.marcar(arq, marcas)
            if corte:
                from PIL import Image
                x, y, w, h = (int(v * cd.ESCALA) for v in corte)
                Image.open(arq).crop((x, y, x + w, y + h)).save(arq, optimize=True)
            if nome in ('09_prender_ponta', '10_prender_comeco'):
                cobrir(arq)
            print(arq.name)

        def em_volta(b, folga=8, n=1):
            return (b[0] - folga, b[1] - folga / 2, b[2] + 2 * folga, b[3] + folga, n)

        esq = ed.onde('NomeDaClasse', 0)
        x0, y0 = esq[0] + esq[2] / 2 - 147, esq[1] - 8      # canto da caixa da esquerda
        corte = (x0 - 32, y0 - 76, 790, 505)
        lado = (x0 + 400, y0 - 40, 360, 210)
        foto('01_pecas', [(x0 - 6, y0 - 6, 308, 104, 1), (x0 + 412, y0 - 6, 308, 104, 2), (x0 - 6, y0 + 278, 210, 86, 3), (x0 + 420, y0 + 196, 160, 38, 4)])
        nome = ed.onde('NomeDaClasse', 1)
        ed.duplo('NomeDaClasse', 1)
        foto('02_nome', [em_volta(nome, 14)], lado)
        ed.digita('Personagem')
        ed.duplo('+ Dado: tipo', 1)
        foto('03_dado', [(x0 + 420, y0 + 38, 120, 24, 1)], lado)
        ed.solta()
        ed.linhas('+ Dado: tipo', P['dados'], 1, foto=lambda: foto('04_linha_nova', [(x0 + 412, y0 + 60, 308, 30, 1)], lado))
        ed.linhas('+ Metodo(): resposta', P['metodos'], 1)
        ed.solta()
        foto('05_personagem', (), lado)
        ed.duplo('NomeDaClasse', 0)
        ed.digita('Missao')
        ed.linhas('+ Dado: tipo', M['dados'], 0)
        ed.linhas('+ Metodo(): resposta', M['metodos'], 0)
        ed.solta()
        # a lista: dois cliques no nome abrem a escrita; mais dois na palavra escolhem só ela
        alvo = (x0 + 98, y0 + 317)
        pg.mouse.dblclick(*alvo)
        pg.wait_for_timeout(500)
        pg.mouse.dblclick(*alvo)
        pg.wait_for_timeout(300)
        foto('06_lista', (), (x0 - 32, y0 + 262, 360, 130))
        ed.digita('StatusDaMissao')
        ed.linhas('Valor', L['dados'], 0)
        ed.solta()
        foto('07_sem_seta', (), corte, PROVAS)
        a, b = ed.onde('0..*', 0), ed.onde('1', 0)
        print('rótulos', a, b)
        xs, ys = a[0] + a[2] / 2 - 26 * .89, a[1] + a[3] / 2 + 14 * .89
        xp = b[0] + b[2] / 2 + 28 * .89
        pg.mouse.click((xs + xp) / 2, ys)
        pg.wait_for_timeout(300)
        foto('08_seta_escolhida', [(xp, ys - 40, 0, 0, 1), (xs, ys - 40, 0, 0, 2)], (x0 + 300, y0 - 30, 430, 266))
        # primeiro a ponta, depois o começo: na ordem contrária, o draw.io pode deixar o 0..* perto da ponta
        ed.arrasta((xp, ys), ed.meio('Personagem', 0), lambda: foto('09_prender_ponta', (), corte))
        ed.arrasta((xs, ys), ed.meio('Missao', 0), lambda: foto('10_prender_comeco', (), corte))
        ed.solta()
        foto('11_pronto', (), corte, PROVAS)      # o desenho completo é a resposta: fica fora do material
        textos = pg.evaluate("Array.from(new Set(Array.from(document.querySelectorAll('svg foreignObject div')).map(e => e.innerText.trim())))")
        faltam = [t for v in esperado.values() for t in v['dados'] + v['metodos'] if t not in textos]
        print('linhas que faltam no desenho feito pela tela:', faltam or 'nenhuma')
        nav.close()


if __name__ == '__main__':
    quais = sys.argv[1:] or ['diagramas', 'telas']
    if 'diagramas' in quais:
        with ThreadPoolExecutor(4) as ex:
            for d in ex.map(um_diagrama, DIAGRAMAS.items()):
                print(d.name)
    if 'telas' in quais:
        telas()
