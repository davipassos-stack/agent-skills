import re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter

plano = open('/home/user/agent-skills/produto/ia-pequenos-negocios/manuscrito/04-plano.md').read()
rows = re.findall(r'^\| (\d+) \| (.+?) \| (.+?) \|$', plano, re.M)
assert [int(d) for d,_,_ in rows] == list(range(1,31)), 'o plano precisa ter os dias 1 a 30'
def bloco(d): return min((d-1)//7, 3)  # check-in 1: dias 1-7, 2: 8-14, 3: 15-21, 4: 22-30
weeks = {}
for d,t,c in rows: weeks.setdefault(bloco(int(d)), []).append((int(d),t,c))
test = len(sys.argv) > 1 and sys.argv[1]=="test"

NAVY='13213C'; AMBER='F2A516'; SOFT='F6F7FA'
H=Font(name='Calibri', bold=True, color='FFFFFF'); HF=PatternFill('solid', fgColor=NAVY)
T=Font(name='Calibri', bold=True, size=16, color=NAVY); B=Font(bold=True)
thin=Side(style='thin', color='D9DDE5'); BOX=Border(top=thin,bottom=thin,left=thin,right=thin)
INPUT=PatternFill('solid', fgColor='FFF7E6'); CALC=PatternFill('solid', fgColor='EEF2F8')

wb=Workbook()
# --- Como usar
ws=wb.active; ws.title='Como usar'
lines=[('Desafio 30 Dias — IA para Pequenos Negócios em 10 Passos',T),('',None),
('Como usar esta planilha',B),
('1. Aba "Painel": na semana 1, só anote os números do jeito que o negócio funciona hoje (é a linha de base). Nas semanas 2 a 4, anote os números de cada semana.',None),
('2. Células em amarelo claro são para você preencher. Células em azul claro são calculadas automaticamente: não apague as fórmulas.',None),
('3. Aba "Plano 30 dias": marque "Sim" em cada tarefa concluída. O progresso é calculado sozinho.',None),
('4. Nos dias 7, 14, 21 e 30, faça o check-in pelo formulário do desafio e anote a data na tabela "Check-ins". A planilha avisa se o check-in está dentro das regras.',None),
('',None),('Regras do desafio',B),
('• 4 check-ins (dias 7, 14, 21 e 30), cada um com pelo menos 5 tarefas feitas e uma aplicação concreta da semana.',None),
('• Pelo menos 6 dias entre um check-in e o seguinte. Conclua em até 60 dias depois da compra.',None),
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
nomes=['Semana 1 (linha de base)','Semana 2','Semana 3','Semana 4']
sample=[(12,8,20,7,2450,14,4.5,'Nada (linha de base)'),(9,9,24,9,3100,15,4.5,'Respostas rápidas, orçamentos, Perfil no Google'),(9,12,26,10,3500,17,4.6,'Posts, vídeos, combo, pós-venda'),(8,13,27,12,4300,20,4.7,'Indicação, preço real')]
for i in range(4):
    r=5+i
    p.cell(row=r,column=1,value=nomes[i]).font=B
    for j in range(2,13):
        c=p.cell(row=r,column=j); c.border=BOX
        c.fill = CALC if j in (8,9) else INPUT
    p.cell(row=r,column=8,value=f'=IFERROR(G{r}/F{r},"")').number_format='"R$" #,##0.00'
    p.cell(row=r,column=9,value=f'=IFERROR(F{r}/E{r},"")').number_format='0.0%'
    p.cell(row=r,column=7).number_format='"R$" #,##0.00'
    p.cell(row=r,column=2).number_format='DD/MM/YYYY'
    p.cell(row=r,column=11).number_format='0.0'
    if test:
        for col,val in zip((3,4,5,6,7,10,11,12),sample[i]): p.cell(row=r,column=col,value=val)
p['A11']='Comparação do dia 29: semana 1 × semana 4'; p['A11'].font=Font(bold=True,size=13,color=NAVY)
for j,h in enumerate(['Número','Semana 1','Semana 4','Variação','Leitura'],1):
    c=p.cell(row=12,column=j,value=h); c.font=H; c.fill=HF; c.border=BOX
mets=[('Horas em tarefas repetitivas','C',True),('Contatos novos','D',False),('Conversão','I',False),('Ticket médio (R$)','H',False),('Clientes que voltaram','J',False),('Faturamento (R$)','G',False)]
for k,(nome,col,menor) in enumerate(mets):
    r=13+k
    p.cell(row=r,column=1,value=nome).border=BOX
    p.cell(row=r,column=2,value=f'={col}5').border=BOX
    p.cell(row=r,column=3,value=f'={col}8').border=BOX
    v=p.cell(row=r,column=4,value=f'=IFERROR(IF(OR(B{r}="",C{r}=""),"",(C{r}-B{r})/B{r}),"")'); v.number_format='+0.0%;-0.0%;0.0%'; v.border=BOX; v.fill=CALC
    if menor:
        txt=f'=IF(D{r}="","",IF(D{r}<0,"Melhorou (menos horas)",IF(D{r}>0,"Piorou","Igual")))'
    else:
        txt=f'=IF(D{r}="","",IF(D{r}>0,"Melhorou",IF(D{r}<0,"Piorou","Igual")))'
    c=p.cell(row=r,column=5,value=txt); c.border=BOX; c.fill=CALC
    fmt={'I':'0.0%','H':'"R$" #,##0.00','G':'"R$" #,##0.00'}.get(col,'0')
    p.cell(row=r,column=2).number_format=fmt; p.cell(row=r,column=3).number_format=fmt
p['A20']='Lembrete: números de poucas semanas oscilam por acaso (feriado, chuva, dia de pagamento), e neste mês você mudou várias coisas ao mesmo tempo. Olhe a tendência e escolha UM próximo teste.'
p['A20'].font=Font(italic=True,color='5B6475')
for j,w in enumerate([30,14,16,14,16,10,16,15,12,14,11,34],1): p.column_dimensions[get_column_letter(j)].width=w
p.freeze_panes='B5'

# --- Plano 30 dias
q=wb.create_sheet('Plano 30 dias')
q['A1']='Plano de 30 dias'; q['A1'].font=T
q['A2']='Marque "Sim" quando concluir cada tarefa. Os dias não precisam ser seguidos.'
for j,h in enumerate(['Check-in','Dia','Tarefa','Passo','Feito?'],1):
    c=q.cell(row=4,column=j,value=h); c.font=H; c.fill=HF; c.border=BOX
temas=['Check-in 1 · dias 1–7 · medir e preparar','Check-in 2 · dias 8–14 · atendimento','Check-in 3 · dias 15–21 · atrair e vender mais','Check-in 4 · dias 22–30 · fidelizar, organizar e revisar']
feitos_teste={0:7,1:6,2:5,3:4}  # no teste, o check-in 4 fica abaixo do mínimo
r=5; ranges={}
for w in range(4):
    s0=r
    for i,(d,t,c) in enumerate(weeks[w]):
        vals=[temas[w],d,t,c,'Sim' if (test and i<feitos_teste[w]) else 'Não']
        for j,v in enumerate(vals,1):
            cell=q.cell(row=r,column=j,value=v); cell.border=BOX; cell.alignment=Alignment(wrap_text=True,vertical='top')
        q.cell(row=r,column=5).fill=INPUT
        r+=1
    ranges[w]=(s0,r-1)
start,end=5,r-1
dv=DataValidation(type='list', formula1='"Sim,Não"', allow_blank=False); q.add_data_validation(dv); dv.add(f'E{start}:E{end}')
q.conditional_formatting.add(f'E{start}:E{end}', CellIsRule(operator='equal', formula=['"Sim"'], fill=PatternFill('solid', fgColor='D7F0E0'), font=Font(color='1F8A4C', bold=True)))
for j,w in enumerate([30,6,62,10,10],1): q.column_dimensions[get_column_letter(j)].width=w

# progresso geral
q['G4']='Progresso'; q['G4'].font=H; q['G4'].fill=HF; q['H4'].fill=HF
q['G5']='Tarefas concluídas'; q['H5']=f'=COUNTIF(E{start}:E{end},"Sim")&" de "&COUNTA(C{start}:C{end})'
q['G6']='Progresso geral'; q['H6']=f'=COUNTIF(E{start}:E{end},"Sim")/COUNTA(C{start}:C{end})'; q['H6'].number_format='0%'
for rr in (5,6):
    q.cell(row=rr,column=8).fill=CALC; q.cell(row=rr,column=7).border=BOX; q.cell(row=rr,column=8).border=BOX

# check-ins
hdr2=['Check-in','Tarefas feitas','Data do check-in','Dias desde o anterior','Situação']
for j,h in enumerate(hdr2,7):
    c=q.cell(row=8,column=j,value=h); c.font=H; c.fill=HF; c.border=BOX; c.alignment=Alignment(wrap_text=True)
datas_teste=['05/01/2027','12/01/2027','19/01/2027','23/01/2027']
from datetime import datetime
for w in range(4):
    rr=9+w; a,b=ranges[w]
    q.cell(row=rr,column=7,value=f'Check-in {w+1} (dia {[7,14,21,30][w]})').border=BOX
    c=q.cell(row=rr,column=8,value=f'=COUNTIF(E{a}:E{b},"Sim")&" de "&COUNTA(C{a}:C{b})'); c.fill=CALC; c.border=BOX
    d=q.cell(row=rr,column=9,value=datetime.strptime(datas_teste[w],'%d/%m/%Y') if test else None); d.fill=INPUT; d.border=BOX; d.number_format='DD/MM/YYYY'
    if w==0:
        e=q.cell(row=rr,column=10,value='—')
    else:
        e=q.cell(row=rr,column=10,value=f'=IF(OR(I{rr}="",I{rr-1}=""),"",I{rr}-I{rr-1})')
    e.fill=CALC; e.border=BOX
    regra_int = 'TRUE' if w==0 else f'AND(J{rr}<>"",J{rr}>=6)'
    st=(f'=IF(COUNTIF(E{a}:E{b},"Sim")<5,"Faltam "&(5-COUNTIF(E{a}:E{b},"Sim"))&" tarefa(s) para o mínimo de 5",'
        f'IF(I{rr}="","Pronto para o check-in",'
        f'IF({regra_int},"OK","Espere 6 dias desde o check-in anterior")))')
    s_=q.cell(row=rr,column=11,value=st); s_.fill=CALC; s_.border=BOX
q.conditional_formatting.add('K9:K12', CellIsRule(operator='equal', formula=['"OK"'], fill=PatternFill('solid', fgColor='D7F0E0'), font=Font(color='1F8A4C', bold=True)))
q['G14']='Situação do desafio'; q['G14'].font=B
q['H14']='=IF(COUNTIF(K9:K12,"OK")=4,"Concluído! O Nível 2 chega em até 5 dias úteis no e-mail da compra","Check-ins OK: "&COUNTIF(K9:K12,"OK")&" de 4")'
q['H14'].fill=CALC
q['G15']='A planilha é só para você se organizar: o que vale para o prêmio é o que você envia pelo formulário.'
q['G15'].font=Font(italic=True,color='5B6475')
for col,w in zip('GHIJK',[24,14,14,12,40]): q.column_dimensions[col].width=w
q.freeze_panes='A5'
wb.save(sys.argv[2] if len(sys.argv)>2 else 'out.xlsx')
print('tarefas:', end-start+1, 'por check-in:', {k+1:len(v) for k,v in weeks.items()})
