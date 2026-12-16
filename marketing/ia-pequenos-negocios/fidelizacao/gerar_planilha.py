import re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter

plano = open('/home/user/agent-skills/produto/ia-pequenos-negocios/manuscrito/04-plano.md').read()
semana0 = re.findall(r'- \[ \] (.+)', plano.split('## Semana 1')[0])
rows = re.findall(r'^\| (\d+) \| (.+?) \| (\d+) \|$', plano, re.M)
weeks = {}
for d,t,c in rows: weeks.setdefault((int(d)-1)//5+1, []).append((int(d),t,int(c)))
test = len(sys.argv) > 1 and sys.argv[1]=="test"

NAVY='13213C'; AMBER='F2A516'; SOFT='F6F7FA'
H=Font(name='Calibri', bold=True, color='FFFFFF'); HF=PatternFill('solid', fgColor=NAVY)
T=Font(name='Calibri', bold=True, size=16, color=NAVY); B=Font(bold=True)
thin=Side(style='thin', color='D9DDE5'); BOX=Border(top=thin,bottom=thin,left=thin,right=thin)
INPUT=PatternFill('solid', fgColor='FFF7E6'); CALC=PatternFill('solid', fgColor='EEF2F8')

wb=Workbook()
# --- Como usar
ws=wb.active; ws.title='Como usar'
lines=[('Desafio 30 Dias — IA para Pequenos Negócios',T),('',None),
('Como usar esta planilha',B),
('1. Aba "Painel": na semana 0, só anote os números do jeito que o negócio funciona hoje. Nas semanas 1 a 4, anote os números de cada semana.',None),
('2. Células em amarelo claro são para você preencher. Células em azul claro são calculadas automaticamente: não apague as fórmulas.',None),
('3. Aba "Plano 30 dias": marque "Sim" em cada tarefa concluída. O progresso é calculado sozinho.',None),
('4. No fim de cada semana, envie o registro da semana pelo formulário do desafio e marque na tabela "Registros enviados".',None),
('',None),('Regras do desafio',B),
('• Envie os 5 registros (semanas 0 a 4) em até 60 dias depois da compra.',None),
('• O prêmio depende de aplicar e medir, não de o número ter melhorado.',None),
('• Quem conclui ganha acesso gratuito ao Nível 2, liberado em até 5 dias úteis no e-mail da compra.',None),
('• Não informe dados dos seus clientes no formulário. Os números do seu negócio são opcionais: pode enviar só a variação em %.',None),
('',None),('Links',B),
('Formulário do desafio: [link do formulário]',None),('Política de privacidade: [link]',None)]
for i,(txt,f) in enumerate(lines,1):
    c=ws.cell(row=i,column=1,value=txt)
    if f: c.font=f
    c.alignment=Alignment(wrap_text=True, vertical='top')
ws.column_dimensions['A'].width=110

# --- Painel
p=wb.create_sheet('Painel')
p['A1']='Painel de 5 números'; p['A1'].font=T
p['A2']='Uma linha por semana. Amarelo: você preenche. Azul: calculado.'
hdr=['Semana','Data de início','Horas em tarefas repetitivas','Contatos novos','Orçamentos ou atendimentos','Vendas','Faturamento (R$)','Ticket médio (R$)','Conversão','Clientes que voltaram','Nota no Google','O que mudei nesta semana']
for j,h in enumerate(hdr,1):
    c=p.cell(row=4,column=j,value=h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=BOX
p.row_dimensions[4].height=45
sample=[(12,8,20,7,2450,14,4.5,'Nada (linha de base)'),(10,9,24,9,3100,16,4.5,'Respostas rápidas no WhatsApp'),(9,11,26,10,3500,17,4.6,'Acompanhamento de orçamentos'),(8,13,25,11,3900,19,4.6,'Perfil no Google completo'),(8,14,27,12,4300,20,4.7,'Combo de revisão')]
for i in range(5):
    r=5+i
    p.cell(row=r,column=1,value=f'Semana {i}').font=B
    for j in range(2,13):
        c=p.cell(row=r,column=j); c.border=BOX
        c.fill = CALC if j in (8,9) else INPUT
    p.cell(row=r,column=8,value=f'=IFERROR(G{r}/F{r},"")').number_format='"R$" #,##0.00'
    p.cell(row=r,column=9,value=f'=IFERROR(F{r}/E{r},"")').number_format='0.0%'
    p.cell(row=r,column=7).number_format='"R$" #,##0.00'
    p.cell(row=r,column=2).number_format='DD/MM/YYYY'
    p.cell(row=r,column=11).number_format='0.0'
    if test:
        h,ct,o,v,f,cv,n,m=sample[i]
        for col,val in zip((3,4,5,6,7,10,11,12),(h,ct,o,v,f,cv,n,m)): p.cell(row=r,column=col,value=val)
p['A11']='Comparação: semana 0 × semana 4'; p['A11'].font=Font(bold=True,size=13,color=NAVY)
for j,h in enumerate(['Número','Semana 0','Semana 4','Variação','Leitura'],1):
    c=p.cell(row=12,column=j,value=h); c.font=H; c.fill=HF; c.border=BOX
mets=[('Horas em tarefas repetitivas','C',True),('Contatos novos','D',False),('Conversão','I',False),('Ticket médio (R$)','H',False),('Clientes que voltaram','J',False),('Faturamento (R$)','G',False)]
for k,(nome,col,menor) in enumerate(mets):
    r=13+k
    p.cell(row=r,column=1,value=nome).border=BOX
    p.cell(row=r,column=2,value=f'={col}5').border=BOX
    p.cell(row=r,column=3,value=f'={col}9').border=BOX
    v=p.cell(row=r,column=4,value=f'=IFERROR(IF(OR(B{r}="",C{r}=""),"",(C{r}-B{r})/B{r}),"")'); v.number_format='+0.0%;-0.0%;0.0%'; v.border=BOX; v.fill=CALC
    if menor:
        txt=f'=IF(D{r}="","",IF(D{r}<0,"Melhorou (menos horas)",IF(D{r}>0,"Piorou","Igual")))'
    else:
        txt=f'=IF(D{r}="","",IF(D{r}>0,"Melhorou",IF(D{r}<0,"Piorou","Igual")))'
    c=p.cell(row=r,column=5,value=txt); c.border=BOX; c.fill=CALC
    fmt={'I':'0.0%','H':'"R$" #,##0.00','G':'"R$" #,##0.00'}.get(col,'0')
    p.cell(row=r,column=2).number_format=fmt; p.cell(row=r,column=3).number_format=fmt
p['A20']='Lembrete: números de poucas semanas oscilam por acaso (feriado, chuva, dia de pagamento). Olhe a tendência, não um dia isolado.'
p['A20'].font=Font(italic=True,color='5B6475')
for j,w in enumerate([30,14,16,14,16,10,16,15,12,14,11,34],1): p.column_dimensions[get_column_letter(j)].width=w
p.freeze_panes='B5'

# --- Plano 30 dias
q=wb.create_sheet('Plano 30 dias')
q['A1']='Plano de 30 dias'; q['A1'].font=T
q['A2']='Marque "Sim" quando concluir cada tarefa.'
for j,h in enumerate(['Semana','Dia','Tarefa','Capítulo','Feito?'],1):
    c=q.cell(row=4,column=j,value=h); c.font=H; c.fill=HF; c.border=BOX
temas={0:'Semana 0 · linha de base',1:'Semana 1 · atendimento',2:'Semana 2 · atrair clientes',3:'Semana 3 · vender mais',4:'Semana 4 · gestão e ajuste'}
r=5; ranges={}
def add(sem,dia,tarefa,cap,i):
    global r
    vals=[temas[sem],dia,tarefa,cap,'Sim' if (test and (sem<3 or i%2==0)) else 'Não']
    for j,v in enumerate(vals,1):
        c=q.cell(row=r,column=j,value=v); c.border=BOX; c.alignment=Alignment(wrap_text=True,vertical='top')
    q.cell(row=r,column=5).fill=INPUT
    r+=1
start=r
for i,t in enumerate(semana0): add(0,'Antes',t,'2–3',i)
ranges[0]=(start,r-1)
for w in range(1,5):
    s=r
    for i,(d,t,c) in enumerate(weeks[w]): add(w,d,t,c,i)
    ranges[w]=(s,r-1)
end=r-1
dv=DataValidation(type='list', formula1='"Sim,Não"', allow_blank=False); q.add_data_validation(dv); dv.add(f'E{start}:E{end}')
q.conditional_formatting.add(f'E{start}:E{end}', CellIsRule(operator='equal', formula=['"Sim"'], fill=PatternFill('solid', fgColor='D7F0E0'), font=Font(color='1F8A4C', bold=True)))
for j,w in enumerate([28,8,62,10,10],1): q.column_dimensions[get_column_letter(j)].width=w
# progresso
q['G4']='Progresso'; q['G4'].font=H; q['G4'].fill=HF; q['H4'].fill=HF
q['G5']='Tarefas concluídas'; q['H5']=f'=COUNTIF(E{start}:E{end},"Sim")&" de "&COUNTA(C{start}:C{end})'
q['G6']='Progresso geral'; q['H6']=f'=COUNTIF(E{start}:E{end},"Sim")/COUNTA(C{start}:C{end})'; q['H6'].number_format='0%'
for w in range(5):
    a,b=ranges[w]; rr=8+w
    q.cell(row=rr,column=7,value=temas[w])
    c=q.cell(row=rr,column=8,value=f'=COUNTIF(E{a}:E{b},"Sim")/COUNTA(C{a}:C{b})'); c.number_format='0%'
for rr in list(range(5,7))+list(range(8,13)):
    q.cell(row=rr,column=8).fill=CALC; q.cell(row=rr,column=7).border=BOX; q.cell(row=rr,column=8).border=BOX
q['G15']='Registros enviados'; q['G15'].font=H; q['G15'].fill=HF; q['H15'].fill=HF
for w in range(5):
    rr=16+w
    q.cell(row=rr,column=7,value=f'Registro {w}').border=BOX
    c=q.cell(row=rr,column=8,value='Sim' if (test and w<4) else 'Não'); c.fill=INPUT; c.border=BOX
dv2=DataValidation(type='list', formula1='"Sim,Não"'); q.add_data_validation(dv2); dv2.add('H16:H20')
q.conditional_formatting.add('H16:H20', CellIsRule(operator='equal', formula=['"Sim"'], fill=PatternFill('solid', fgColor='D7F0E0')))
q['G21']='Situação do desafio'; q['G21'].font=B
q['H21']='=IF(COUNTIF(H16:H20,"Sim")=5,"Concluído! Aguarde a liberação do Nível 2","Faltam "&(5-COUNTIF(H16:H20,"Sim"))&" registro(s)")'
q['H21'].fill=CALC
q.column_dimensions['G'].width=28; q.column_dimensions['H'].width=40
q.freeze_panes='A5'
wb.save(sys.argv[2] if len(sys.argv)>2 else 'out.xlsx')
print('tarefas:', end-start+1, 'semana0:', len(semana0), 'semanas:', {k:len(v) for k,v in weeks.items()})
