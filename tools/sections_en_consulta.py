# -*- coding: utf-8 -*-
# English versions of the public reference pages: Join, Joint work record, Sources, Glossary, Site map, Accessibility.
PT = 'index.html'
PTL = ' <span class="ptl">(in Portuguese)</span>'
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSc1W7-zTPsGncU4e_-fFnc_9ZrOMfHCiWnp7qSjiMf7Q9Ezug/viewform'

PARTICIPE = f'''<section id="s-participe">
<h2>Join Justiça Verde at TRF1</h2>
<div class="resumo"><span class="rot">In brief</span><p class="lead">Justiça Verde grows with each edition thanks to those willing to help. To take part, fill in the request below: it is sent from your own e-mail to the Regional Oversight Office, which replies with the next steps. For a T-shirt or vest, use the clothing form.</p></div>
<div class="part">
<form id="fpart" class="pform" novalidate>
<fieldset><legend>About you</legend>
<label>Name<input name="nome" autocomplete="name" required></label>
<label>Court or institution<input name="lot" placeholder="E.g. 2nd Federal Court of Santarém/SJPA"></label>
<div class="pchips" role="radiogroup" aria-label="Profile">
<label><input type="radio" name="perfil" value="Magistrado(a) federal" required> Judge</label>
<label><input type="radio" name="perfil" value="Servidor(a) da Justiça Federal"> Court staff</label>
<label><input type="radio" name="perfil" value="Parceiro(a) — instituição, universidade ou sociedade civil"> Partner</label>
</div></fieldset>
<fieldset><legend>How you would like to take part</legend>
<div class="pchk">
<label><input type="checkbox" name="int" value="Integrar uma equipe nas próximas edições"> Join a team in future editions</label>
<label><input type="checkbox" name="int" value="Apoiar a minha vara na triagem e no saneamento"> Support my court in screening and case clean-up</label>
<label><input type="checkbox" name="int" value="Participar do plantio de mudas em Manaus (04/12/2026)"> Take part in the tree planting in Manaus (4 Dec)</label>
<label><input type="checkbox" name="int" value="Receber notícias do projeto"> Receive news about the project</label>
</div></fieldset>

<label>Message (optional)<textarea name="msg" rows="3"></textarea></label>
<p class="perr" id="perr" role="alert"></p>
<div class="ini-cta"><button type="submit" class="btn-p">Send from my e-mail</button><button type="button" class="btn-s" id="pcopy">Copy the request</button></div>
<p class="tiny">Recipient: corregedoria@trf1.jus.br. The site does not store what you type: the text is put together in your browser and sent by your own e-mail program. The request is written in Portuguese, the working language of the Regional Oversight Office.</p>
</form>
<aside class="pside">
<div class="vbox"><b>Request your T-shirt or vest</b><p>The T-shirt is for all participants; the vest is for federal judges working on environmental cases. The request goes to the project organisers, who confirm by e-mail.</p><a class="btn-p" href="{FORM}" target="_blank" rel="noopener">Request my clothing</a> <span class="tiny">(form in Portuguese)</span></div>
<img src="assets/vestimentas/camiseta.jpg" width="1280" height="853" loading="lazy" alt="Justiça Verde T-shirt, front and back.">
<img src="assets/vestimentas/colete.jpg" width="1280" height="853" loading="lazy" alt="Justiça Verde vest, front and back.">
<div class="box"><b>Spread the word</b><p class="tiny" style="margin:6px 0 10px">Send this page to colleagues who would like to take part.</p><button type="button" class="btn-s" id="pshare">Share the page</button></div>
</aside>
</div>
</section>'''

INDICADORES = f'''<section id="s-indicadores">
<h2>Record of joint work</h2>

<div class="resumo"><span class="rot">In brief</span><p class="lead">The case records show the situation of each case. Collaborative management also requires a record of the relationship with the court: what was agreed with the presiding judge, what the judge kept for themselves and what the court registry took on. Adding six columns to the spreadsheet, filled in by the team as the work goes on, makes it possible to produce these indicators.</p></div><div class="fazer"><span class="rot">What to do</span><ul><li>Add the six proposed columns to the spreadsheet and fill them in as the work goes on.</li><li>Record, for each case, what was agreed with the presiding judge and who carries out the step.</li></ul></div>
<div class="box"><table><thead><tr><th>New column in the spreadsheet</th><th>Indicator it produces</th><th class="hide-s">Why it matters</th></tr></thead><tbody>
<tr><td><b>Agreed with the presiding judge</b><div class="tiny">yes, no, under discussion</div></td><td>Share of cases with prior agreement, by court</td><td class="hide-s">Records the court's agreement and protects the judge who provides support.</td></tr>
<tr><td><b>Kept by the presiding judge</b></td><td>Cases the presiding judge kept</td><td class="hide-s">Avoids duplicated work and conflict with the court's workflow.</td></tr>
<tr><td><b>Who carries it out</b><div class="tiny">team, registry, presiding judge</div></td><td>Distribution of steps between team, registry and presiding judge</td><td class="hide-s">Records the participation of the court's staff.</td></tr>
<tr><td><b>Deadline</b><div class="tiny">limitation period, hearing, time limit</div></td><td>Cases with a deadline before the scheduled hearing</td><td class="hide-s">Supports a request to bring the hearing forward.</td></tr>
<tr><td><b>Status of the draft</b><div class="tiny">prepared, uploaded, signed</div></td><td>Drafts prepared before the on-site stage, by team</td><td class="hide-s">Measures the result of the preparatory phase.</td></tr>
<tr><td><b>Workflow change explained to the court</b></td><td>Routines handed over to the court's staff</td><td class="hide-s">Records the routines that remain in the court once the support ends.</td></tr>
</tbody></table></div>
<div class="note t"><b>Prerequisites.</b> An appointment act covering the whole period of work, including the preparatory phase; registration of the supporting judge in the court, with access to the drafts of all judicial posts; and a reference staff member, appointed by the court, for civil and criminal matters. A table for each court, showing the status of each item, helps identify obstacles in advance.</div>
<div class="note g"><b>Indicators already available.</b> The split between legal and registry steps, dependence on the court's systems, the potential for batch processing and the hearings scheduled for 2027 appear on the pages <a href="{PT}#divisao" hreflang="pt-BR">Division of work</a> and <a href="{PT}#riscos" hreflang="pt-BR">Risks</a>{PTL}.</div>

<details class="sobre"><summary>About these data</summary><p><b>Subject:</b> indicators not yet recorded in the spreadsheets that would make it possible to follow the joint work with each court.<br><b>Scope:</b> proposed indicators, still without data. <b>Breakdown:</b> court and team.</p></details>
</section>'''

FONTES = f'''<section id="s-fontes">
<h2>Sources and updates</h2>
<p class="lead">Documents and databases behind the figures, reference dates, update policy and table downloads. The documents are in Portuguese.</p>

<h3 class="st">Update policy</h3>
<div class="box"><p style="margin:0">The panel is updated when the teams return revised spreadsheets or when new official data arrive. Each update is dated at the top of the page and recorded under <a href="#atualizacoes">News</a>, and the figures of the previous version are kept so that the <a href="{PT}#panorama" hreflang="pt-BR">Caseload overview</a>{PTL} can show the change. The reference date of the data is always given next to the date the site was updated, because the two do not coincide.</p></div>
<h3 class="st">Sources used</h3>
<div class="box"><div class="scroll"><table><thead><tr><th>Source</th><th>Date or position</th><th>What it provides</th><th>Where it is used</th></tr></thead><tbody>
<tr><td>Case clean-up spreadsheets of the seven teams, prepared by the Regional Oversight Office</td><td>Records up to 21 Nov 2026; days pending as of about 13 Nov 2026</td><td>6,219 cases from the 14 courts, with the step required, urgency, cause of delay and treatment group</td><td>Figures and all caseload and action pages</td></tr>
<tr><td>Order Presi 26193164</td><td>29 Oct 2026, with CNJ data from January to September 2026</td><td>TRF1 environmental caseload (75,040) and new cases (7,570)</td><td>Project and governance; Priorities</td></tr>
<tr><td>Extraction by the Data Science Coordination Unit (COCID), document 26192329</td><td>October 2026 (cited on 29 Oct 2026)</td><td>6,402 cases from the 14 priority courts</td><td>Methodology</td></tr>
<tr><td>Order 26203650 of the Regional Oversight Office and list of teams</td><td>3 Nov 2026</td><td>Initial allocation and final composition of the teams</td><td>Teams</td></tr>
<tr><td>CNJ Quality Award list</td><td>Position as of 21 Oct 2026</td><td>3,726 cases from 202 courts outside the 14 priority courts</td><td>Other courts</td></tr>
<tr><td>Responses of the courts in administrative file SEI 0035696-80.2026.4.01.8000</td><td>Up to 21 Nov 2026</td><td>43 replies to the Regional Oversight Office's notice</td><td>Other courts</td></tr>
<tr><td>Order DIGES 26254516</td><td>10 Nov 2026</td><td>Conditions for overtime in the preparatory phase</td><td>Project and governance; News</td></tr>
<tr><td>Order 26373112 of the Regional Inspector General</td><td>27 Nov 2026</td><td>Proposed appointments for Phase III and cases screened by team</td><td>News</td></tr>
<tr><td>List of the teams for the on-site stage</td><td>27 Nov 2026</td><td>Cases flagged as ready for a judgment on the merits, by team</td><td>News</td></tr>
<tr><td>Manaus city government (Civil Defence and Selva system of the State University of Amazonas), Agência Brasil, BNC Amazonas, Amazonas Atual, Metro News, Rede Onda Digital and Folha de Pernambuco</td><td>23 Sep to 5 Dec 2026</td><td>Air quality in Manaus during the wildfires</td><td>Overview</td></tr>
<tr><td>Administrative file SEI 0035696-80.2026.4.01.8000</td><td>2026</td><td>Scope of the edition, governance and timeline</td><td>Project and governance</td></tr>
</tbody></table></div></div>
<h3 class="st">Table downloads</h3>
<div class="box"><p style="margin:0">Every table in the panel can be downloaded as a spreadsheet (CSV, semicolon-separated) using the <b>Download table</b> button below it. The files contain the aggregate figures shown on the page; they hold no individual case data.</p></div>
</section>'''

GLOSSARIO = '''<section id="s-glossario">
<h2>Glossary</h2>
<p class="lead">Terms used in the panel, in the sense in which they appear on its pages.</p>
<dl class="gloss"><dt>Case record (ficha)</dt><dd>Entry for each case in the clean-up spreadsheets, filled in from reading the case documents: pending step, urgency, cause of delay, treatment group and remarks.</dd><dt>Clean-up spreadsheet</dt><dd>Spreadsheet given to each team with the cases of its courts. The seven spreadsheets add up to 6,219 cases.</dd><dt>Treatment group</dt><dd>Set of cases that call for the same act, allowing a standard draft and batch processing. Only some records have a group filled in.</dd><dt>Judicial act, registry step and awaiting</dt><dd>Classification of who must act: the judge, with a decision, order or judgment; the registry, with a clerical act; or no one for now, because the case is awaiting a time limit or a reply.</dd><dt>Act that can be prepared in advance</dt><dd>Decision or procedural order that the team can draft before the on-site stage.</dd><dt>On-site stage</dt><dd>Work of the teams in Manaus, from 30 Nov 2026, set aside for judgments, cases ready for decision and the review of limitation periods.</dd><dt>Urgent</dt><dd>Case flagged as urgent in its record, with the reason given in the remarks. A limitation period to be checked is the most frequent reason.</dd><dt>Limitation period to be checked</dt><dd>Sign, noted in the record, that the limitation period may have expired or be close to expiring. It must be checked against the case file.</dd><dt>No activity for more than 100 days</dt><dd>Case with no step recorded in PJe for more than one hundred days, according to the list from which the spreadsheet was built.</dd><dt>Net pending time</dt><dd>Time the case has been pending, excluding periods of suspension, as given in the data extraction.</dd><dt>Not opened during reading</dt><dd>Cases that could not be consulted during reading, usually because of secrecy or restricted access, and that were therefore left out of the diagnosis.</dd><dt>Wrong case class</dt><dd>Case registered under a class other than the one that matches its content, which leads it to be counted under a different target.</dd><dt>Suspension without a recorded step</dt><dd>Case suspended in practice but without the corresponding step in the system, so that it is still counted as pending.</dd><dt>GUT matrix</dt><dd>Prioritisation method that scores gravity, urgency and tendency from 1 to 5; the priority is the product of the three scores.</dd><dt>IAD (Demand Clearance Index)</dt><dd>Ratio between cases closed and new cases. Above 100%, the caseload shrinks.</dd><dt>CNJ national targets</dt><dd>Annual targets of the Brazilian Judiciary. The panel refers to Target 1 (deciding more cases than are filed), Target 2 (deciding the oldest cases) and Target 6 (giving priority to environmental cases).</dd><dt>Presiding judge (juiz natural)</dt><dd>Judge in charge of the court where the case is pending, who makes the decisions even when the drafts are prepared by the team.</dd></dl>
</section>'''


def _li(href, nome, desc, pt=False):
    if pt:
        return f'<li><a href="{PT}{href}" hreflang="pt-BR">{nome}</a><span>{desc}</span></li>'
    return f'<li><a href="{href}">{nome}</a><span>{desc}</span></li>'


MAPA = ('<section id="s-mapa">\n<h2>Site map</h2>\n'
 '<p class="lead">The English version has four groups and 18 pages. The pages used by the teams during the work are available in Portuguese only and are listed at the end. To find a topic, use the search at the top of the menu (shortcut: the / key).</p>\n'
 '<div class="mapa">'
 '<div class="box"><h3>Home</h3><p class="mg">To begin: what the project is, the news, the photos and how to take part.</p><ul>'
 + _li('#inicio', 'Overview', 'What it is, figures and schedule') + _li('#atualizacoes', 'News', 'Dated record of activities')
 + _li('#carrosseis', 'Carousels', 'News pieces for social media') + _li('#galeria', 'Gallery', 'Photos of the project, day by day')
 + _li('#participe', 'Join', 'Take part and request your T-shirt') + '</ul></div>'
 '<div class="box"><h3>About the project</h3><p class="mg">Scope, management, legal framework and tools.</p><ul>'
 + _li('#regiao', 'Project and governance', 'Scope, management and timeline') + _li('#normativos', 'Legal framework', 'CNJ and TRF1 acts')
 + _li('#sinergia', 'Sinergia Project', 'Artificial intelligence tools') + _li('#indicadores', 'Record of joint work', 'What to note during the work')
 + _li('#faq', 'FAQ', 'What it is and how to use it') + '</ul></div>'
 '<div class="box"><h3>Technical studies</h3><p class="mg">To go further: NAT Ambiental studies, Inter-American law and background documents.</p><ul>'
 + _li('#opinioes', 'Technical opinions', 'NAT Ambiental studies') + _li('#notas', 'Technical notes', 'Background documents')
 + _li('#interamericano', 'Inter-American law', 'Court and Commission in environmental cases') + _li('#memoria', 'Memory and Reparation', 'Cultural heritage in the decisions')
 + '</ul></div>'
 '<div class="box"><h3>Reference</h3><p class="mg">Terms, sources, this map and accessibility.</p><ul>'
 + _li('#glossario', 'Glossary', 'Terms used in the panel') + _li('#fontes', 'Sources and updates', 'Documents, dates and downloads')
 + _li('#mapa', 'Site map', 'Index of pages') + _li('#acessibilidade', 'Accessibility', 'Features and limitations') + '</ul></div>'
 '<div class="box"><h3>In Portuguese only</h3><p class="mg">Working pages of the teams: caseload diagnosis, team pages and results.</p><ul>'
 + _li('#panorama', 'Caseload overview', 'Figures and main findings', True) + _li('#processos', 'Cases', 'Classes and pending steps', True)
 + _li('#unidades', 'Courts', 'Comparison without ranking', True) + _li('#gargalos', 'Causes of delay', 'Judicial acts, registry and external factors', True)
 + _li('#instrucao', 'Evidence and expert reports', 'Evidence, expert reports and service of process', True) + _li('#cegos', 'Blind spots', 'What the statistics do not show', True)
 + _li('#demais', 'Other courts', '3,726 cases outside the 14 courts', True) + _li('#equipe', 'My team', 'Caseload, urgent cases and comparison', True)
 + _li('#prioridades', 'Priorities', 'Where to start and effect on targets', True) + _li('#riscos', 'Immediate risks', 'Limitation periods, urgent cases and hearings', True)
 + _li('#dicas', 'Tips from 2025', 'Lessons from the previous edition', True) + _li('#divisao', 'Division of work', 'Team, registry and on-site stage', True)
 + _li('#andamento', '8th edition in figures', 'Partial progress of the 2026 edition', True) + _li('#base', 'Methodology', 'Scope, variables and limits', True)
 + '</ul></div></div>\n</section>')

ACESSIBILIDADE = '''<section id="s-acessibilidade">
<h2>Accessibility</h2>
<p class="lead">Accessibility features of the panel and known limitations.</p>

<div class="box"><p style="margin-top:0">We want as many people as possible to be able to use this panel. It was built so that it is possible to:</p>
<ul class="lst"><li>zoom the page up to 300% without text running off the screen;</li><li>move through every page using only the keyboard, with the <b>Skip to content</b> link at the top of the page;</li><li>use screen readers: images have text descriptions and tables have headers;</li><li>print or save each page as a PDF, without the navigation menu;</li><li>download the tables as spreadsheets, to read them in another program.</li></ul>
<h3>Known limitations</h3>
<ul class="lst"><li>Some bar charts convey proportion through width and colour; the figures appear next to each bar, but the visual comparison has no text equivalent.</li><li>In coloured tables, a stronger colour indicates higher values; the figure is always written in the cell.</li><li>Wide tables require horizontal scrolling on small screens.</li><li>Some pages and linked documents are available in Portuguese only.</li></ul>
<p style="margin-bottom:0">If you have difficulty accessing the panel, contact your team's coordination or the Regional Oversight Office.</p></div>
</section>'''

CONSULTA = [PARTICIPE, INDICADORES, FONTES, GLOSSARIO, MAPA, ACESSIBILIDADE]
