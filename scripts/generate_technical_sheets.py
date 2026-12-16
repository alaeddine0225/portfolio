"""Build the six E5 dossiers from verified mission text and editorial additions.

Run with Python plus reportlab, pillow and pypdf. No server command is executed.
"""
from pathlib import Path
import re
from html import unescape, escape
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak,
    Table, TableStyle, Image, Preformatted
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from PIL import Image as PILImage, ImageOps
from io import BytesIO
from pypdf import PdfReader
from technical_sheet_content import DATA

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/documents'
ACCENT = colors.HexColor('#805718')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle('TitleE5', parent=styles['Title'], fontSize=20, leading=25, textColor=ACCENT, spaceAfter=12))
styles.add(ParagraphStyle('Label', parent=styles['BodyText'], fontSize=9, leading=12, textColor=ACCENT, spaceAfter=10))
styles.add(ParagraphStyle('CodeE5', fontName='Courier', fontSize=8.5, leading=12, backColor=colors.HexColor('#f2f3f5'), borderPadding=10, spaceAfter=14))
styles['BodyText'].fontSize = 10.5
styles['BodyText'].leading = 15
styles['BodyText'].spaceAfter = 11
styles['Heading2'].textColor = ACCENT
styles['Heading2'].spaceBefore = 8
styles['Heading2'].fontSize = 12
styles['Heading2'].leading = 15
styles['Heading2'].spaceAfter = 6
styles.add(ParagraphStyle('CellE5', parent=styles['BodyText'],fontSize=9.5,leading=13,spaceAfter=0))
styles.add(ParagraphStyle('ChapterE5', parent=styles['TitleE5'], keepWithNext=True))
styles.add(ParagraphStyle('CoverE5', parent=styles['TitleE5'], fontSize=26, leading=33, alignment=0, spaceAfter=25))

class DossierTemplate(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == 'ChapterE5':
            label = flowable.getPlainText()
            key = 'chapter-' + str(self.page)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label, key, level=0)
            self.notify('TOCEntry', (0, label, self.page, key))


def plain(text):
    return unescape(re.sub('<[^>]+>', '', text)).strip()
def para(text, style='BodyText'):
    return Paragraph(escape(text), styles[style])
def footer(c, doc):
    c.setStrokeColor(colors.HexColor('#d8cbb1'))
    c.line(42, 42, 553, 42)
    c.setFont('Helvetica', 8)
    c.setFillColor(colors.HexColor('#666666'))
    c.drawString(42, 28, 'Alaeddine Moussadak | BTS SIO SISR | Dossier technique E5')
    c.drawRightString(553, 28, str(doc.page))
def table(headers, rows, widths):
    cells = [[para(str(c), 'CellE5') for c in row] for row in [headers, *rows]]
    t = Table(cells, colWidths=widths, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#ece1cb')),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('BOX',(0,0),(-1,-1),.5,colors.HexColor('#c6bca9')),
        ('INNERGRID',(0,0),(-1,-1),.3,colors.HexColor('#ddd5c7')),
        ('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),
        ('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),6),
    ]))
    return t
def diagram(labels):
    d = Drawing(510,100)
    for i,label in enumerate(labels):
        x = i * 103
        d.add(Rect(x,15,94,65,rx=7,ry=7,fillColor=colors.HexColor('#f5eddf'),strokeColor=ACCENT))
        words = label.split()
        lines=['']
        for w in words:
            if len(lines[-1]+' '+w)>17:lines.append(w)
            else:lines[-1]=(lines[-1]+' '+w).strip()
        for j,line in enumerate(lines):d.add(String(x+47,57-j*12,line,fontName='Helvetica',fontSize=8,textAnchor='middle'))
        if i<4:
            d.add(Line(x+94,47,x+103,47,strokeColor=ACCENT))
    return d

def generate():
    OUT.mkdir(exist_ok=True)
    for number, old in enumerate((3,4,5,8,9,12),1):
        info = DATA[old]
        src = (ROOT / f'missions/mission-{old}.html').read_text()
        title = plain(re.search(r'<h1>(.*?)</h1>',src,re.S).group(1))
        period = plain(re.search(r'<header.*?<p>(.*?)</p>',src,re.S).group(1))
        sections = {}
        for h,b in re.findall(r'<section class="cv-card">\s*<h2>(.*?)</h2>(.*?)</section>',src,re.S):
            sections[plain(h)] = [plain(p) for p in re.findall(r'<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>',b,re.S)]
        story=[
            Spacer(1,60), para('BTS SIO - OPTION SISR / ÉPREUVE E5', 'Label'),
            Paragraph(escape(title), styles['CoverE5']),
            para('Dossier technique de réalisation professionnelle'),
            Spacer(1,20),
            table(['Identification','Informations'],[
                ('Auteur','Alaeddine Moussadak'),
                ('Entreprise','AESysteme'),
                ('Période',period),
                ('Réalisation','Principalement seul, en autonomie'),
                ('Interlocuteur','Ando, mon collègue chez AESysteme : attribution des tâches et aide en cas de difficulté technique'),
            ],[135,376]),
            Spacer(1,20),
            Paragraph('Organisation et lecture du dossier',styles['Heading2']),
            para('Ando est mon collègue chez AESysteme. C’est lui qui me confie les tâches et m’aide en cas de difficulté technique. J’ai organisé mes recherches et la mise en œuvre principalement en autonomie, avec son aide ponctuelle lorsque cela était nécessaire. Le chapitre de cadrage détaille mon rôle et les étapes décrivent le travail technique.'),
            para('Ce dossier sépare les réalisations documentées, les explications techniques et les contrôles proposés. Les captures sont commentées et les résultats non attestés restent signalés.'),
            PageBreak(),Paragraph('Sommaire',styles['TitleE5']),
            para('Les numéros renvoient aux pages du PDF. Cliquer sur un chapitre pour le consulter.'),
        ]
        toc=TableOfContents()
        toc.levelStyles=[ParagraphStyle('TOCE5',fontName='Helvetica',fontSize=11,leading=16,spaceBefore=10,leftIndent=0,rightIndent=25)]
        story.extend([toc,PageBreak()])
        chapter=0
        def page(heading):
            nonlocal chapter
            if chapter:story.append(PageBreak())
            chapter+=1
            story.append(para(f'E5 / MISSION {number} / CHAPITRE {chapter:02}', 'Label'))
            story.append(Paragraph(escape(f'{chapter}. {heading}'),styles['ChapterE5']))
        def texts(values):
            story.extend(para(v) for v in values)
        def selected(*names):
            for name in names:
                if name in sections:
                    vals=sections[name]
                    if vals:
                        story.append(KeepTogether([Paragraph(escape(name),styles['Heading2']),para(vals[0])]))
                        texts(vals[1:])
        page('Cadrage et organisation de la mission')
        story += [Paragraph(escape(title),styles['Heading2']),para(period)]
        texts(["Auteur : Alaeddine Moussadak. Organisation : AESysteme. Document associé au portfolio E5 ; il ne remplace pas une annexe officielle E6.",
               "Lecture du dossier : les actions réalisées sont issues des fiches de mission et du journal. Les explications techniques et les exemples proposés sont distingués des preuves d’exécution. Une capture de configuration n’équivaut pas à un résultat de test."])
        selected('Organisation du projet et mon rôle','Durée')
        selected('Contexte et besoin','Contexte et acteurs','Contexte','Enonce')
        page('Environnement et architecture technique')
        architecture_labels={
            3:['Comprendre le stockage des données','Distinguer les identifiants et les relations','Construire les correspondances','Exploiter les dépendances'],
            4:['Chaîne de transfert','Traitement des images','Séparation des environnements','Vérification des connexions'],
            5:['Du navigateur aux données','Rôle de Docker et des volumes','Évolution de la version cible','Caractéristiques observées'],
            8:['Accès distant et autorisations','Écoute SSH et systemd','Filtrage réseau','Comptes et responsabilités'],
            9:['Base et outil d’administration','Tables de migration et permissions','Base et filestore','Indépendance de n8n'],
            12:['Rôle du brassage','Périmètre de l’intervention','Informations techniques non relevées','Durée et lieu'],
        }
        for label,text in zip(architecture_labels[old],info['architecture']):
            story.append(KeepTogether([Paragraph(escape(label),styles['Heading2']),para(text)]))
        story.append(Paragraph('Composants et responsabilités',styles['Heading2']))
        story.append(table(['Élément','Rôle dans la mission'],info['rows'],[155,356]))
        story += [Spacer(1,14), diagram(info['flow']), para("Schéma logique explicatif réalisé pour ce dossier : il représente les rôles et dépendances, pas les adresses ni la topologie complète du site.",'Label')]
        page('Déroulement et étapes de réalisation')
        selected('Expression du besoin','Objectifs','Déroulement détaillé','Déroulement détaillé — mars et avril 2026','Étapes de mise en œuvre','Tâches réalisées')
        # Detailed historical narrative complements short initial implementation lists.
        if old in (5,8):
            selected('Déroulement technique détaillé')
        if old==12:selected('Déroulement de l’intervention')
        page('Difficultés, décisions et adaptation')
        story.append(Paragraph('Analyse des difficultés et des limites',styles['Heading2']))
        texts(info['extra'])
        selected('Difficultés et choix techniques','De la méthode manuelle à l’automatisation','Prolongements documentés vers Odoo 19','Solution retenue et justification','Analyse critique et limites','Recul sur la procédure')
        for filename,heading,caption in info['evidence']:
            page(heading)
            texts([caption])
            path=ROOT/'assets/preuves'/filename
            with PILImage.open(path) as im:
                oriented = ImageOps.exif_transpose(im).convert('RGB')
                if old == 12 and oriented.width > oriented.height:
                    oriented = oriented.rotate(-90, expand=True)
                w,h = oriented.size
                image_data = BytesIO()
                oriented.save(image_data, format='JPEG', quality=92)
                image_data.seek(0)
            scale=min(511/w,485/h)
            story += [Image(image_data,width=w*scale,height=h*scale),Spacer(1,13)]
            if old==12:
                texts(["Lecture de la preuve : cette vue permet de commenter l’organisation physique et le besoin de repérage. Elle ne permet pas de confirmer l’état des liens ni l’accès aux services depuis les postes.",
                       "La mission comprend le débrassage, le rebrassage et l’étiquetage décrits par le candidat. Les références exactes de ports et les paramètres Wi-Fi ne sont pas inventés à partir de la photo."])
            elif old==3:
                texts(["Lecture de la preuve : suivre un objet central, identifier ses dépendances et rapprocher les noms techniques des champs métier. Les couleurs appartiennent au schéma personnel ; leur légende reste celle de l’auteur, sans ajouter de validation de migration.",
                       "Limite : une relation représentée ne donne pas les valeurs réelles ni les résultats d’un import. Les schémas documentent une analyse, pas une recette de la base finale."])
            else:
                texts(["Lecture de la preuve : identifier le composant, son rôle et les paramètres visibles, puis rapprocher cet extrait du déroulement décrit. Les numéros de mission figurant dans certaines anciennes captures suivent l’ancienne numérotation du portfolio.",
                       "Limite : aucun mot de passe n’est reconstitué et aucun état actuel du serveur n’est déduit de cette image. Les résultats confirmés sont recensés dans le chapitre de validation."])
        page('Procédure expliquée et repères techniques')
        texts(["Les éléments ci-dessous servent à comprendre ou préparer une intervention autorisée. Ils ne constituent pas une nouvelle manipulation réalisée par le candidat. Aucune commande serveur n’est exécutée pendant la génération de ce PDF."])
        story.append(Paragraph('Exemple technique commenté',styles['Heading2']))
        story.append(Preformatted(info['code'],styles['CodeE5']))
        story.append(Paragraph('Explication et précautions',styles['Heading2']))
        texts(info['code_notes'])
        texts(["Avant une réutilisation : identifier l’environnement concerné, vérifier les droits et la documentation locale, puis tester sur un périmètre isolé. Ne jamais copier des paramètres sensibles depuis un dossier public.",
               "Pour constituer une preuve d’exécution, conserver ensuite la date, le périmètre, la sortie pertinente et l’interprétation du résultat. Masquer les identifiants avant toute diffusion."])
        page('Contrôles, résultats et critères de validation')
        texts(["Le tableau distingue les contrôles décrits dans la documentation des résultats effectivement attestés. « Non attesté » ne signifie pas nécessairement un échec ; cela indique l’absence de preuve suffisante dans les éléments disponibles."])
        story.append(table(['Contrôle','Critère','État documenté'],info['checks'],[125,190,196]))
        story.append(Spacer(1,12))
        selected('Tests et résultat obtenu','Tests, résultats et limites','Résultat, compétences et bilan')
        if old==9:selected('Suite de la mission — sauvegarde de préproduction')
        page('Exploitation, risques et amélioration')
        story.append(table(['Situation','Conséquence possible','Mesure proposée'],info['risks'],[135,165,211]))
        story.append(Spacer(1,14))
        texts(["Les mesures du tableau sont des recommandations de suivi, pas des actions supplémentaires déclarées réalisées. Leur mise en œuvre doit être adaptée au périmètre et approuvée par le responsable.",
               "Une intervention se termine aussi par la transmission : expliquer ce qui a changé, où se trouve la documentation et quelles limites demeurent. Un document peut être utile même s’il identifie honnêtement les contrôles absents.",
               "Pour une opération future, noter la situation initiale, le changement attendu et le moyen de revenir à l’état précédent. Définir les critères de réussite avant de lancer l’action facilite la décision d’accepter ou de reprendre le travail.",
               "La confidentialité fait partie de la qualité du dossier. Les données clients, mots de passe et coordonnées techniques sensibles ne sont pas nécessaires pour démontrer la compréhension des mécanismes. Les captures déjà anonymisées sont privilégiées."])
        page('Bilan personnel, compétences et traçabilité')
        selected('Bilan personnel','Compétences et bilan personnel','Compétences, résultat et bilan','Compétences mobilisées','Compétences développées')
        story.append(Paragraph('Sources internes et portée des preuves',styles['Heading2']))
        texts(info['sources'])
        texts(["Les chapitres explicatifs sont une mise en forme pédagogique des éléments disponibles ; ils ne changent pas la chronologie ni les résultats du journal. Les questions non résolues doivent être présentées comme telles à l’oral.",
               "Pour présenter cette mission, je dois pouvoir expliquer le besoin, justifier une décision technique, lire une preuve et reconnaître ce qu’elle ne démontre pas. Le nombre de pages ne remplace pas cette maîtrise."])
        url=f'https://alaeddine0225.github.io/portfolio/missions/mission-{old}.html'
        story.append(Paragraph(f'<link href="{url}" color="#805718">Mission et autres preuves dans le portfolio</link>',styles['BodyText']))
        dest=OUT/f'e5-fiche-technique-mission-{number}.pdf'
        DossierTemplate(str(dest),pagesize=(595,842),leftMargin=42,rightMargin=42,topMargin=42,bottomMargin=54,
                          title=title+' — dossier technique E5',author='Alaeddine Moussadak').multiBuild(story,onFirstPage=footer,onLaterPages=footer)
        count=len(PdfReader(dest).pages)
        assert count>=10,(dest,count)
        print(f'Mission {number}: {count} pages / {chapter} chapitres')
if __name__=='__main__':generate()
