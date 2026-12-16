"""Gera as 4 planilhas do Nível 2.

Uso:
  python3 gerar_planilhas.py <pasta_saida>           # planilhas em branco (para o cliente)
  python3 gerar_planilhas.py <pasta_saida> --teste   # com dados de teste (para conferir as fórmulas)
"""
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

out = sys.argv[1]; TESTE = '--teste' in sys.argv
os.makedirs(out, exist_ok=True)
NAVY = '13213C'
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor=NAVY)
T = Font(bold=True, size=16, color=NAVY); B = Font(bold=True)
thin = Side(style='thin', color='D9DDE5'); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
IN = PatternFill('solid', fgColor='FFF7E6'); CA = PatternFill('solid', fgColor='EEF2F8')
BRL = '"R$" #,##0.00'; PCT = '0.0%'; DATA = 'DD/MM/YYYY'

def header(ws, row, names, widths=None):
    for j, n in enumerate(names, 1):
        c = ws.cell(row=row, column=j, value=n); c.font = H; c.fill = HF; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[row].height = 32
    for j, w in enumerate(widths or [], 1): ws.column_dimensions[L(j)].width = w

def cell(ws, ref, value=None, fill=None, fmt=None, bold=False):
    c = ws[ref]
    if value is not None: c.value = value
    if fill: c.fill = fill
    if fmt: c.number_format = fmt
    if bold: c.font = B
    c.border = BOX
    return c

def como_usar(wb, titulo, linhas):
    ws = wb.active; ws.title = 'Como usar'
    ws['A1'] = titulo; ws['A1'].font = T
    for i, t in enumerate(linhas, 3):
        ws.cell(row=i, column=1, value=t).alignment = Alignment(wrap_text=True, vertical='top')
    ws.column_dimensions['A'].width = 110

# ---------------------------------------------------------------- 1. Precificação
def precificacao():
    wb = Workbook()
    como_usar(wb, 'Precificação por canal', [
        '1. Na aba "Parâmetros", preencha suas despesas fixas do mês, quantas unidades vende no mês (somando tudo), o custo da sua hora de trabalho, os impostos e a margem que deseja.',
        '2. Ainda em "Parâmetros", ajuste os 3 canais de venda com as taxas que você paga em cada um (cartão, aplicativo, etc.).',
        '3. Na aba "Produtos", preencha custo direto, minutos de trabalho e o preço que pratica hoje em cada canal.',
        '4. A planilha mostra o PREÇO MÍNIMO em cada canal para atingir a margem desejada e a MARGEM REAL com o preço atual.',
        'Fórmula do preço mínimo: (custo total + taxa fixa do canal) ÷ (1 − taxa % do canal − impostos % − margem desejada %).',
        'Impostos dependem do seu enquadramento: confirme o percentual com o seu contador.',
        'Amarelo: você preenche. Azul: calculado (não apague as fórmulas).'])
    p = wb.create_sheet('Parâmetros')
    p['A1'] = 'Parâmetros'; p['A1'].font = T
    rows = [('Despesas fixas do mês (aluguel, salários, contas)', 3000 if TESTE else None, BRL),
            ('Unidades vendidas no mês (todas somadas)', 1000 if TESTE else None, '0'),
            ('Despesa fixa por unidade', '=IFERROR(B3/B4,0)', BRL),
            ('Custo da sua hora de trabalho', 10 if TESTE else None, BRL),
            ('Impostos sobre a venda (%)', 0.06 if TESTE else None, PCT),
            ('Margem de lucro desejada (%)', 0.20 if TESTE else None, PCT)]
    for i, (rot, val, fmt) in enumerate(rows, 3):
        cell(p, f'A{i}', rot)
        cell(p, f'B{i}', val, CA if i == 5 else IN, fmt)
    header(p, 11, ['Canal', 'Taxa (%)', 'Taxa fixa por venda (R$)'], [48, 16, 22])
    canais = [('Balcão (cartão)', 0.03, 0), ('WhatsApp / Pix', 0, 0), ('Aplicativo de entrega', 0.27, 0)]
    for i, (n, t, f) in enumerate(canais, 12):
        cell(p, f'A{i}', n, IN); cell(p, f'B{i}', t, IN, PCT); cell(p, f'C{i}', f, IN, BRL)
    s = wb.create_sheet('Produtos')
    s['A1'] = 'Produtos'; s['A1'].font = T
    s['A2'] = 'Nomes dos canais vêm da aba Parâmetros.'
    cols = ['Produto', 'Custo direto (R$)', 'Minutos de trabalho', 'Custo do tempo', 'Despesa fixa', 'Custo total']
    for k in range(3):
        cols += [f'Preço atual · canal {k+1}', f'Preço mínimo · canal {k+1}', f'Margem real · canal {k+1}']
    header(s, 4, cols, [26, 14, 12, 12, 12, 12] + [14, 14, 13] * 3)
    for k in range(3):
        s.cell(row=3, column=7 + 3 * k, value=f"=Parâmetros!A{12+k}").font = B
    teste = [('Bolo de cenoura', 10, 30, [30, 28, 35])]
    for r in range(5, 55):
        i = r - 5
        dado = teste[i] if (TESTE and i < len(teste)) else None
        cell(s, f'A{r}', dado[0] if dado else None, IN)
        cell(s, f'B{r}', dado[1] if dado else None, IN, BRL)
        cell(s, f'C{r}', dado[2] if dado else None, IN, '0')
        cell(s, f'D{r}', f'=IF(A{r}="","",C{r}/60*Parâmetros!$B$6)', CA, BRL)
        cell(s, f'E{r}', f'=IF(A{r}="","",Parâmetros!$B$5)', CA, BRL)
        cell(s, f'F{r}', f'=IF(A{r}="","",B{r}+D{r}+E{r})', CA, BRL)
        for k in range(3):
            c0 = 7 + 3 * k; pa, pm, mr = L(c0), L(c0 + 1), L(c0 + 2); cr = 12 + k
            cell(s, f'{pa}{r}', dado[3][k] if dado else None, IN, BRL)
            den = f'(1-Parâmetros!$B${cr}-Parâmetros!$B$7-Parâmetros!$B$8)'
            cell(s, f'{pm}{r}', f'=IF(A{r}="","",IF({den}<=0,"Revise os %",(F{r}+Parâmetros!$C${cr})/{den}))', CA, BRL)
            cell(s, f'{mr}{r}', f'=IF(OR(A{r}="",{pa}{r}=""),"",({pa}{r}-{pa}{r}*Parâmetros!$B${cr}-Parâmetros!$C${cr}-{pa}{r}*Parâmetros!$B$7-F{r})/{pa}{r})', CA, PCT)
    s.freeze_panes = 'B5'
    p.column_dimensions['A'].width = 48; p.column_dimensions['B'].width = 16
    return wb

# ---------------------------------------------------------------- 2. Curva ABC
def curva_abc():
    wb = Workbook()
    como_usar(wb, 'Curva ABC', [
        '1. Na aba "Dados", cole a lista de produtos com a quantidade vendida e o faturamento do período (um mês é um bom começo). Até 100 produtos.',
        '2. A aba "Curva ABC" ordena do maior para o menor faturamento e classifica cada produto:',
        '   A = produtos que, somados, chegam a 80% do faturamento (o item que cruza os 80% também é A).',
        '   B = os seguintes, até 95%.   C = o restante.',
        '3. Antes de tirar um item C, veja se ele atrai clientes que compram itens A.',
        'Não coloque dados de clientes nesta planilha: só produtos e totais.'])
    d = wb.create_sheet('Dados')
    d['A1'] = 'Dados do período'; d['A1'].font = T
    header(d, 4, ['Produto', 'Quantidade', 'Faturamento (R$)', 'Posição (calculada)'], [32, 12, 18, 14])
    teste = [('Pão francês', 3000, 4500), ('Bolo de pote', 400, 3200), ('Café', 900, 2700), ('Salgado', 600, 2400),
             ('Pão de queijo', 800, 2000), ('Torta', 40, 1200), ('Suco', 150, 900), ('Biscoito', 120, 600),
             ('Geleia', 30, 300), ('Doce de leite', 20, 200)]
    for r in range(5, 105):
        i = r - 5; dado = teste[i] if (TESTE and i < len(teste)) else None
        cell(d, f'A{r}', dado[0] if dado else None, IN)
        cell(d, f'B{r}', dado[1] if dado else None, IN, '0')
        cell(d, f'C{r}', dado[2] if dado else None, IN, BRL)
        cell(d, f'D{r}', f'=IF(OR(A{r}="",C{r}=""),"",RANK(C{r},$C$5:$C$104,0)+COUNTIF($C$5:C{r},C{r})-1)', CA, '0')
    c = wb.create_sheet('Curva ABC')
    c['A1'] = 'Curva ABC'; c['A1'].font = T
    header(c, 4, ['Posição', 'Produto', 'Faturamento (R$)', 'Participação', 'Acumulado', 'Classe'], [9, 32, 18, 13, 13, 9])
    for r in range(5, 105):
        pos = r - 4
        cell(c, f'A{r}', pos, None, '0')
        cell(c, f'B{r}', f'=IFERROR(INDEX(Dados!$A$5:$A$104,MATCH(A{r},Dados!$D$5:$D$104,0)),"")', CA)
        cell(c, f'C{r}', f'=IF(B{r}="","",INDEX(Dados!$C$5:$C$104,MATCH(A{r},Dados!$D$5:$D$104,0)))', CA, BRL)
        cell(c, f'D{r}', f'=IF(B{r}="","",C{r}/SUM(Dados!$C$5:$C$104))', CA, PCT)
        cell(c, f'E{r}', f'=IF(B{r}="","",SUM($D$5:D{r}))', CA, PCT)
        prev = '0' if r == 5 else f'E{r-1}'
        cell(c, f'F{r}', f'=IF(B{r}="","",IF({prev}<0.8,"A",IF({prev}<0.95,"B","C")))', CA)
    c['H4'] = 'Resumo'; c['H4'].font = H; c['H4'].fill = HF
    for col in 'IJ': c[f'{col}4'].fill = HF
    c['I4'] = 'Produtos'; c['J4'] = '% do faturamento'; c['I4'].font = H; c['J4'].font = H
    for i, k in enumerate('ABC', 5):
        cell(c, f'H{i}', f'Classe {k}', bold=True)
        cell(c, f'I{i}', f'=COUNTIF($F$5:$F$104,"{k}")', CA, '0')
        cell(c, f'J{i}', f'=IFERROR(SUMIF($F$5:$F$104,"{k}",$C$5:$C$104)/SUM($C$5:$C$104),0)', CA, PCT)
    c.column_dimensions['H'].width = 12; c.column_dimensions['I'].width = 11; c.column_dimensions['J'].width = 17
    c.freeze_panes = 'A5'
    return wb

# ---------------------------------------------------------------- 3. Fluxo de caixa
def fluxo():
    wb = Workbook()
    como_usar(wb, 'Fluxo de caixa com projeção', [
        '1. Na aba "Lançamentos", registre cada entrada e saída: data, tipo (Entrada ou Saída), categoria, forma de pagamento e valor (sempre positivo).',
        '2. Na aba "Resumo", informe o ano, o saldo no início do ano e o último mês já fechado (1 a 12).',
        '3. O resumo soma tudo por mês. A projeção dos 3 meses seguintes usa a média dos 3 últimos meses fechados.',
        '4. Use a coluna "Ajuste" da projeção para gastos ou receitas que você já sabe que vão acontecer (13º, IPVA, data forte). Saídas extras com sinal negativo.',
        'É uma projeção simples, para planejar. Não substitui a contabilidade.'])
    l = wb.create_sheet('Lançamentos')
    l['A1'] = 'Lançamentos'; l['A1'].font = T
    header(l, 4, ['Data', 'Tipo', 'Categoria', 'Forma de pagamento', 'Valor (R$)', 'Mês (calculado)'], [13, 11, 22, 20, 14, 14])
    teste = []
    if TESTE:
        ent = {1: 10000, 2: 9000, 3: 11000, 4: 12000}; sai = {1: 8000, 2: 8500, 3: 9000, 4: 9500}
        for m in ent:
            teste += [(dt.date(2027, m, 10), 'Entrada', 'Vendas', 'Pix', ent[m] * 0.6), (dt.date(2027, m, 20), 'Entrada', 'Vendas', 'Cartão', ent[m] * 0.4),
                      (dt.date(2027, m, 5), 'Saída', 'Fornecedores', 'Boleto', sai[m])]
    dv = DataValidation(type='list', formula1='"Entrada,Saída"'); l.add_data_validation(dv); dv.add('B5:B1004')
    for r in range(5, 1005):
        i = r - 5; dado = teste[i] if i < len(teste) else None
        cell(l, f'A{r}', dado[0] if dado else None, IN, DATA)
        cell(l, f'B{r}', dado[1] if dado else None, IN)
        cell(l, f'C{r}', dado[2] if dado else None, IN)
        cell(l, f'D{r}', dado[3] if dado else None, IN)
        cell(l, f'E{r}', dado[4] if dado else None, IN, BRL)
        cell(l, f'F{r}', f'=IF(A{r}="","",YEAR(A{r})*100+MONTH(A{r}))', CA, '0')
    s = wb.create_sheet('Resumo')
    s['A1'] = 'Resumo mensal e projeção'; s['A1'].font = T
    for i, (rot, val, fmt) in enumerate([('Ano', 2027, '0'), ('Saldo no início do ano (R$)', 5000 if TESTE else None, BRL),
                                          ('Último mês fechado (1 a 12)', 4 if TESTE else None, '0')], 3):
        cell(s, f'A{i}', rot, bold=True); cell(s, f'B{i}', val, IN, fmt)
    header(s, 7, ['Mês', 'Entradas', 'Saídas', 'Resultado', 'Saldo acumulado'], [30, 15, 15, 15, 17])
    meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    for m in range(1, 13):
        r = 7 + m; chave = f'($B$3*100+{m})'
        cell(s, f'A{r}', meses[m - 1])
        cell(s, f'B{r}', f'=SUMIFS(Lançamentos!$E$5:$E$1004,Lançamentos!$F$5:$F$1004,{chave},Lançamentos!$B$5:$B$1004,"Entrada")', CA, BRL)
        cell(s, f'C{r}', f'=SUMIFS(Lançamentos!$E$5:$E$1004,Lançamentos!$F$5:$F$1004,{chave},Lançamentos!$B$5:$B$1004,"Saída")', CA, BRL)
        cell(s, f'D{r}', f'=B{r}-C{r}', CA, BRL)
        cell(s, f'E{r}', f'=$B$4+SUM($D$8:D{r})', CA, BRL)
    s['A22'] = 'Projeção dos próximos 3 meses'; s['A22'].font = Font(bold=True, size=13, color=NAVY)
    s['A23'] = 'Média dos 3 últimos meses fechados. Precisa de pelo menos 3 meses fechados.'
    header(s, 24, ['Mês projetado', 'Entradas (média)', 'Saídas (média)', 'Ajuste (R$)', 'Resultado', 'Saldo projetado'])
    s.column_dimensions['F'].width = 17
    okm = 'AND(ISNUMBER($B$5),$B$5>=3,$B$5<=12)'
    med_e = f'AVERAGE(INDEX($B$8:$B$19,$B$5-2):INDEX($B$8:$B$19,$B$5))'
    med_s = f'AVERAGE(INDEX($C$8:$C$19,$B$5-2):INDEX($C$8:$C$19,$B$5))'
    for k in range(1, 4):
        r = 24 + k
        cell(s, f'A{r}', f'=IF({okm},"Mês "&($B$5+{k})&IF($B$5+{k}>12," (ano seguinte)",""),"Informe o último mês fechado (3 a 12)")', CA)
        cell(s, f'B{r}', f'=IF({okm},{med_e},"")', CA, BRL)
        cell(s, f'C{r}', f'=IF({okm},{med_s},"")', CA, BRL)
        cell(s, f'D{r}', (-2000 if (TESTE and k == 2) else None), IN, BRL)
        cell(s, f'E{r}', f'=IF({okm},B{r}-C{r}+N(D{r}),"")', CA, BRL)
        base = f'INDEX($E$8:$E$19,$B$5)' if k == 1 else f'F{r-1}'
        cell(s, f'F{r}', f'=IF({okm},{base}+E{r},"")', CA, BRL)
    return wb

# ---------------------------------------------------------------- 4. Régua de reativação
def regua():
    wb = Workbook()
    como_usar(wb, 'Régua de reativação', [
        '1. Use CÓDIGOS no lugar dos nomes (C001, C002...). Guarde a lista "código → nome" separada, só com você.',
        '2. Preencha a data do último atendimento, o ciclo normal de volta (em dias) e se o cliente AUTORIZOU receber mensagens.',
        '3. A planilha calcula há quantos dias o cliente não volta, a faixa de atraso e a ação. Só quem autorizou recebe mensagem.',
        '4. A data de hoje é calculada automaticamente (célula B3 da aba Clientes). Você pode digitar outra data para simular.',
        'Mensagens sugeridas na aba "Mensagens". Sempre ofereça uma forma fácil de parar de receber.'])
    c = wb.create_sheet('Clientes')
    c['A1'] = 'Clientes para reativar'; c['A1'].font = T
    cell(c, 'A3', 'Data de hoje', bold=True)
    cell(c, 'B3', dt.date(2027, 3, 31) if TESTE else '=TODAY()', IN, DATA)
    header(c, 6, ['Código', 'Último atendimento', 'Ciclo (dias)', 'Autorizou mensagens?', 'Dias sem voltar', 'Dias além do ciclo', 'Faixa', 'Ação'], [10, 16, 11, 14, 13, 13, 18, 38])
    dv = DataValidation(type='list', formula1='"Sim,Não"'); c.add_data_validation(dv); dv.add('D7:D506')
    teste = [('C001', dt.date(2027, 3, 20), 30, 'Sim'), ('C002', dt.date(2027, 2, 15), 30, 'Sim'),
             ('C003', dt.date(2027, 1, 10), 30, 'Sim'), ('C004', dt.date(2026, 11, 1), 30, 'Sim'), ('C005', dt.date(2027, 1, 10), 30, 'Não')]
    for r in range(7, 507):
        i = r - 7; dado = teste[i] if (TESTE and i < len(teste)) else None
        cell(c, f'A{r}', dado[0] if dado else None, IN)
        cell(c, f'B{r}', dado[1] if dado else None, IN, DATA)
        cell(c, f'C{r}', dado[2] if dado else None, IN, '0')
        cell(c, f'D{r}', dado[3] if dado else None, IN)
        cell(c, f'E{r}', f'=IF(OR(A{r}="",B{r}=""),"",$B$3-B{r})', CA, '0')
        cell(c, f'F{r}', f'=IF(OR(E{r}="",C{r}=""),"",E{r}-C{r})', CA, '0')
        cell(c, f'G{r}', f'=IF(F{r}="","",IF(F{r}<=0,"No prazo",IF(F{r}<=30,"Até 30 dias",IF(F{r}<=60,"31 a 60 dias","Mais de 60 dias"))))', CA)
        cell(c, f'H{r}', f'=IF(G{r}="","",IF(D{r}<>"Sim","Não enviar (sem autorização)",IF(G{r}="No prazo","Nada a fazer",IF(G{r}="Até 30 dias","Enviar mensagem 1 (lembrete)",IF(G{r}="31 a 60 dias","Enviar mensagem 2 (sugestão de horário)","Enviar mensagem 3 (novidade ou condição)")))))', CA)
    c['J6'] = 'Resumo'; c['J6'].font = H; c['J6'].fill = HF; c['K6'].fill = HF
    for i, f in enumerate(['No prazo', 'Até 30 dias', '31 a 60 dias', 'Mais de 60 dias'], 7):
        cell(c, f'J{i}', f); cell(c, f'K{i}', f'=COUNTIF($G$7:$G$506,"{f}")', CA, '0')
    cell(c, 'J11', 'Sem autorização', bold=True); cell(c, 'K11', '=COUNTIF($H$7:$H$506,"Não enviar*")', CA, '0')
    c.column_dimensions['J'].width = 18; c.column_dimensions['K'].width = 10
    c.freeze_panes = 'A7'
    m = wb.create_sheet('Mensagens')
    m['A1'] = 'Mensagens sugeridas'; m['A1'].font = T
    msgs = [('Mensagem 1 (lembrete)', 'Oi, [nome]! Tudo bem? Já faz um tempinho desde o seu último [serviço/compra] aqui. Quer que eu reserve um horário para você esta semana? Se preferir não receber estes lembretes, é só me avisar.'),
            ('Mensagem 2 (sugestão de horário)', 'Oi, [nome]! Tenho horário [dia] às [hora] ou [dia] às [hora]. Algum desses fica bom para você? Se não quiser mais receber mensagens, me avise.'),
            ('Mensagem 3 (novidade ou condição)', 'Oi, [nome]! Faz tempo que não te vejo por aqui. Temos [novidade real ou condição], e lembrei de você. Quer aproveitar? Se não quiser mais receber mensagens, é só responder SAIR.')]
    for i, (t, txt) in enumerate(msgs, 3):
        m.cell(row=i, column=1, value=t).font = B
        m.cell(row=i, column=2, value=txt).alignment = Alignment(wrap_text=True)
        m.row_dimensions[i].height = 48
    m.column_dimensions['A'].width = 32; m.column_dimensions['B'].width = 90
    return wb

for nome, f in [('Precificacao-por-Canal', precificacao), ('Curva-ABC', curva_abc),
                ('Fluxo-de-Caixa-com-Projecao', fluxo), ('Regua-de-Reativacao', regua)]:
    f().save(os.path.join(out, nome + '.xlsx'))
print('ok', out, 'teste' if TESTE else 'em branco')
