"""Generate E5 technical sheets from the six published mission pages."""
from pathlib import Path
import re
from html import unescape, escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/documents'
TOOLS = {
3: ("Odoo 12, Odoo 17 initialement puis Odoo 19 ; PostgreSQL ; schémas Freeform.",
    "Analyse de schémas relationnels, tables, champs, clés étrangères et correspondances. Pas de développement de programme dans cette phase."),
4: ("Odoo 12 vers Odoo 19 ; n8n ; PostgreSQL ; scripts Python ; fichiers CSV et images.",
    "Python pour les images ; SQL pour les données ; expressions n8n pour l’orchestration et les correspondances."),
5: ("Ubuntu ; Docker et Compose ; Odoo 17 puis Odoo 19 ; Apache ; PostgreSQL ; Adminer ; Certbot.",
    "Commandes shell ; YAML pour Compose ; fichiers de configuration Odoo et Apache. Versions et matériel historiques non déduits du relevé actuel."),
8: ("Ubuntu ; OpenSSH ; systemd ; UFW ; serveur hébergeant Odoo.",
    "Commandes shell et fichiers de configuration SSH/systemd ; règles de filtrage UFW."),
9: ("PostgreSQL ; Adminer ; bases Odoo et n8n ; sauvegarde de préproduction.",
    "SQL pour l’administration des données et des droits ; interface Adminer ; commandes d’administration serveur."),
12: ("Switchs, panneaux de brassage, cordons RJ45, baies informatiques et bornes Wi-Fi.",
     "Intervention physique et étiquetage ; aucun langage de programmation utilisé. Modèles et quantités de matériel non renseignés.")
}
styles = getSampleStyleSheet()
styles.add(ParagraphStyle('TitleE5', parent=styles['Title'], fontSize=19, leading=24, textColor=colors.HexColor('#805718'), spaceAfter=14))
styles['BodyText'].fontSize = 9.5
styles['BodyText'].leading = 13
styles['BodyText'].spaceAfter = 6
styles['Heading2'].textColor = colors.HexColor('#805718')
styles['Heading2'].spaceBefore = 12

def plain(text):
    return unescape(re.sub('<[^>]+>', '', text)).strip()
def para(text):
    return Paragraph(escape(text), styles['BodyText'])
def footer(c, doc):
    c.setFont('Helvetica', 8)
    c.setFillColor(colors.HexColor('#666666'))
    c.drawString(42, 26, 'Alaeddine Moussadak | BTS SIO SISR | Fiche technique E5')
    c.drawRightString(553, 26, str(doc.page))

def generate():
    OUT.mkdir(exist_ok=True)
    for number, old in enumerate((3, 4, 5, 8, 9, 12), 1):
        src = (ROOT / f'missions/mission-{old}.html').read_text()
        title = plain(re.search(r'<h1>(.*?)</h1>', src, re.S).group(1))
        period = plain(re.search(r'<header.*?<p>(.*?)</p>', src, re.S).group(1))
        url = f'https://alaeddine0225.github.io/portfolio/missions/mission-{old}.html'
        story = [Paragraph('E5 - Fiche technique', styles['TitleE5']),
                 Paragraph(escape(title), styles['Heading1']), para(period),
                 para('Auteur : Alaeddine Moussadak. Organisation : AESysteme.'),
                 para('Document technique associé au portfolio E5 ; ne remplace pas une annexe officielle E6.'),
                 Paragraph('Environnement, outils et langages', styles['Heading2']),
                 para(TOOLS[old][0]), para(TOOLS[old][1])]
        for heading, body in re.findall(r'<section class="cv-card">\s*<h2>(.*?)</h2>(.*?)</section>', src, re.S):
            heading = plain(heading)
            if heading.startswith('Preuves') or heading == 'Fiche technique E5':
                continue
            paragraphs = re.findall(r'<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>', body, re.S)
            if not paragraphs:
                continue
            story.append(KeepTogether([Paragraph(escape(heading), styles['Heading2']), para(plain(paragraphs[0]))]))
            story.extend(para(plain(p)) for p in paragraphs[1:])
        story += [Paragraph('Productions et preuves', styles['Heading2']),
                  para('Les captures, configurations et schémas disponibles sont présentés sur la page de mission. Leur consultation complète cette fiche. Aucun test non documenté n’est ajouté.'),
                  Paragraph(f'<link href="{url}" color="#805718">Consulter la mission et ses preuves dans le portfolio</link>', styles['BodyText']),
                  Spacer(1, 8),
                  para('Les informations non connues restent indiquées comme telles. Les durées calendaires ne sont pas un relevé de jours travaillés.')]
        dest = OUT / f'e5-fiche-technique-mission-{number}.pdf'
        SimpleDocTemplate(str(dest), pagesize=(595,842), leftMargin=42, rightMargin=42,
                          topMargin=42, bottomMargin=44, title=title, author='Alaeddine Moussadak').build(story, onFirstPage=footer, onLaterPages=footer)
        print(dest.name)

if __name__ == '__main__':
    generate()
