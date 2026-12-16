/**
 * Desafio 30 Dias: cria o formulário de check-in, a planilha de respostas e a aba "Situação",
 * que mostra sozinha quem concluiu o desafio.
 *
 * Como usar (uma vez só):
 * 1. Acesse script.google.com, logado na conta Google do negócio, e clique em "Novo projeto".
 * 2. Apague o conteúdo do editor, cole este arquivo inteiro e salve.
 * 3. Troque o LINK_PRIVACIDADE abaixo pelo endereço da sua política de privacidade.
 * 4. Selecione a função criarFormularioDesafio e clique em "Executar". Autorize o acesso quando o Google pedir.
 * 5. Os links aparecem no "Registro de execução". Mande aos compradores só o link do formulário.
 *
 * Depois disso, a aba "Situação" da planilha se atualiza a cada resposta. Quem aparecer como
 * "CONCLUIU" deve ser conferido na Kiwify (compra feita há até 60 dias e sem reembolso) e
 * adicionado como aluno do Nível 2.
 */
const LINK_PRIVACIDADE = 'https://SEU-SITE/privacidade.html';
const MINIMO_TAREFAS = 5;
const DIAS_ENTRE_CHECKINS = 6;
const CHECKINS = [
  {
    "titulo": "Check-in 1 · dias 1 a 7 · medir e preparar",
    "tarefas": [
      "Dia 1: Montar o painel de 5 números e começar a anotar",
      "Dia 2: Escrever a ficha do negócio",
      "Dia 3: Escolher a ferramenta de IA principal, criar a conta e salvar a ficha nela",
      "Dia 4: Listar as 10 perguntas mais frequentes e gerar as respostas (só o rascunho)",
      "Dia 5: Criar o modelo de orçamento e as 3 mensagens de acompanhamento (só o rascunho)",
      "Dia 6: Analisar as avaliações do seu negócio e as de 2 concorrentes",
      "Dia 7: Fechar o painel da semana 1: esta é a sua linha de base"
    ],
    "prova": "Cole uma das respostas que você preparou para as perguntas frequentes (dia 4).",
    "provaAjuda": "Só o texto da resposta. Não cole conversas nem dados de clientes."
  },
  {
    "titulo": "Check-in 2 · dias 8 a 14 · atendimento",
    "tarefas": [
      "Dia 8: Revisar e cadastrar as respostas rápidas no WhatsApp Business",
      "Dia 9: Configurar saudação e ausência; revisar o catálogo",
      "Dia 10: Usar o modelo de orçamento e acompanhar todos os orçamentos parados",
      "Dia 11: Criar etiquetas e passar a perguntar \"como nos conheceu?\"",
      "Dia 12: Completar o Perfil da Empresa no Google (descrição, horários, fotos)",
      "Dia 13: Responder todas as avaliações pendentes",
      "Dia 14: Fechar o painel da semana 2"
    ],
    "prova": "Cole o link do seu Perfil da Empresa no Google. Se o negócio não atende em endereço físico, cole a mensagem de saudação que você configurou.",
    "provaAjuda": "No Google Maps, abra seu perfil, toque em Compartilhar e copie o link."
  },
  {
    "titulo": "Check-in 3 · dias 15 a 21 · atrair e vender mais",
    "tarefas": [
      "Dia 15: Gerar o calendário de posts do mês",
      "Dia 16: Gravar 2 vídeos curtos a partir dos roteiros e publicar o primeiro",
      "Dia 17: Criar 5 ideias de combo e escolher 1 para testar",
      "Dia 18: Treinar as frases de oferta complementar (com a equipe, se houver)",
      "Dia 19: Ativar o pós-venda com pedido de avaliação",
      "Dia 20: Montar a lista de clientes para lembrete e enviar as primeiras mensagens",
      "Dia 21: Fechar o painel da semana 3"
    ],
    "prova": "Descreva o combo que você escolheu testar (o que inclui e o preço) ou cole o link do vídeo que publicou.",
    "provaAjuda": "Uma ou duas linhas bastam."
  },
  {
    "titulo": "Check-in 4 · dias 22 a 30 · fidelizar, organizar e revisar",
    "tarefas": [
      "Dia 22: Criar as regras do programa de indicação",
      "Dia 23: Montar a planilha de caixa",
      "Dia 24: Calcular o preço real de 3 produtos ou serviços principais",
      "Dia 25: Revisar privacidade: configurações da ferramenta e lista de contatos",
      "Dia 26: Ajustar respostas e mensagens com o que você aprendeu no mês",
      "Dia 27: Dia coringa: concluir a tarefa que ficou para trás",
      "Dia 28: Fechar o painel da semana 4",
      "Dia 29: Comparar a semana 1 com a semana 4 e pedir a segunda opinião da IA",
      "Dia 30: Decidir o que manter, ajustar e cortar, e escolher o próximo teste"
    ],
    "prova": "O que você decidiu manter, ajustar e cortar, e qual será o seu próximo teste?",
    "provaAjuda": "Em até 5 linhas. É a decisão do dia 30."
  }
];

function criarFormularioDesafio() {
  const form = FormApp.create('Desafio 30 Dias: check-in');
  form.setDescription(
    'São 4 check-ins: nos dias 7, 14, 21 e 30 do plano do capítulo 9. Em cada um, marque pelo menos ' +
    MINIMO_TAREFAS + ' tarefas feitas e mostre uma aplicação da semana. Espere pelo menos ' +
    DIAS_ENTRE_CHECKINS + ' dias entre um check-in e o seguinte e conclua em até 60 dias depois da compra. ' +
    'Quem conclui ganha acesso gratuito ao Nível 2.\n\n' +
    'Não informe dados dos seus clientes. Seus dados são usados só para acompanhar o desafio e liberar o prêmio. ' +
    'Política de privacidade: ' + LINK_PRIVACIDADE);
  form.setConfirmationMessage('Check-in recebido! Siga para a próxima semana do plano. Depois do check-in 4, o Nível 2 é liberado em até 5 dias úteis no e-mail da compra.');
  form.setProgressBar(true);

  form.addTextItem()
    .setTitle('E-mail usado na compra')
    .setHelpText('É por ele que identificamos sua participação.')
    .setRequired(true)
    .setValidation(FormApp.createTextValidation().requireTextIsEmail().build());

  const qual = form.addMultipleChoiceItem()
    .setTitle('Qual check-in você está enviando?')
    .setRequired(true);

  const paginas = [];
  CHECKINS.forEach((c, i) => {
    const n = i + 1;
    paginas.push(form.addPageBreakItem().setTitle(c.titulo));
    form.addCheckboxItem()
      .setTitle('Check-in ' + n + ': tarefas que você fez')
      .setHelpText('Marque pelo menos ' + MINIMO_TAREFAS + '. A folga cobre o que não se aplica ao seu negócio.')
      .setChoiceValues(c.tarefas)
      .setRequired(true)
      .setValidation(FormApp.createCheckboxValidation()
        .setHelpText('Marque pelo menos ' + MINIMO_TAREFAS + ' tarefas para o check-in valer.')
        .requireSelectAtLeast(MINIMO_TAREFAS).build());
    form.addParagraphTextItem()
      .setTitle('Check-in ' + n + ': ' + c.prova)
      .setHelpText(c.provaAjuda)
      .setRequired(true);
    form.addParagraphTextItem()
      .setTitle('Check-in ' + n + ': números do painel (opcional)')
      .setHelpText(n === 4
        ? 'Se quiser, informe a variação entre a semana 1 e a semana 4, em porcentagem. Não informe dados de clientes.'
        : 'Se quiser, cole os números da semana ou só a variação em porcentagem. Não informe dados de clientes.');
  });

  const final = form.addPageBreakItem().setTitle('Depoimento (opcional)');
  form.addMultipleChoiceItem()
    .setTitle('Autorizo usar meu relato como depoimento, com meu primeiro nome e tipo de negócio')
    .setHelpText('Opcional. Você pode retirar a autorização a qualquer momento.')
    .setChoiceValues(['Sim, autorizo', 'Não autorizo']);

  // No Google Forms, o salto definido numa quebra de página vale para a seção ANTERIOR a ela.
  // Assim, os check-ins 1 a 3 pulam direto para o depoimento; o check-in 4 já segue para ele.
  for (let i = 1; i < paginas.length; i++) paginas[i].setGoToPage(final);
  qual.setChoices(paginas.map((p, i) => qual.createChoice(String(i + 1), p)));

  const planilha = SpreadsheetApp.create('Desafio 30 Dias: respostas');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, planilha.getId());
  PropertiesService.getScriptProperties().setProperty('PLANILHA_ID', planilha.getId());
  ScriptApp.newTrigger('atualizarSituacao').forSpreadsheet(planilha).onFormSubmit().create();

  Logger.log('Formulário (envie este link aos compradores): ' + form.getPublishedUrl());
  Logger.log('Editar formulário: ' + form.getEditUrl());
  Logger.log('Planilha de respostas: ' + planilha.getUrl());
}

/** Lê as respostas e monta a aba "Situação". Roda sozinha a cada resposta; também pode ser executada à mão. */
function atualizarSituacao() {
  const ss = SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('PLANILHA_ID'));
  const respostas = ss.getSheets().find(s => s.getFormUrl());
  const dados = respostas.getDataRange().getValues();
  const cab = dados.shift();
  const col = t => cab.findIndex(h => String(h).indexOf(t) === 0);
  const cEmail = col('E-mail usado na compra');
  const cQual = col('Qual check-in');

  const porEmail = {};
  dados.forEach(l => {
    const email = String(l[cEmail]).trim().toLowerCase();
    const n = Number(l[cQual]);
    if (!email || !n) return;
    // Conta as tarefas comparando com a lista (algumas tarefas têm vírgula, então não dá para separar por vírgula).
    const marcadas = String(l[col('Check-in ' + n + ': tarefas')] || '');
    const tarefas = CHECKINS[n - 1].tarefas.filter(t => marcadas.indexOf(t) !== -1).length;
    const prova = String(l[col('Check-in ' + n + ': ' + CHECKINS[n - 1].prova.slice(0, 20))] || '').trim();
    (porEmail[email] = porEmail[email] || []).push({ n, data: new Date(l[0]), valido: tarefas >= MINIMO_TAREFAS && prova !== '' });
  });

  const saida = [['E-mail', 'Check-in 1', 'Check-in 2', 'Check-in 3', 'Check-in 4', 'Situação', 'Conferir na Kiwify']];
  Object.keys(porEmail).sort().forEach(email => {
    const envios = porEmail[email].filter(e => e.valido).sort((a, b) => a.data - b.data);
    const aceitos = [];
    for (let n = 1; n <= 4; n++) {
      const minimo = n === 1 ? 0 : aceitos[n - 2].getTime() + DIAS_ENTRE_CHECKINS * 864e5;
      const e = envios.find(x => x.n === n && x.data.getTime() >= minimo);
      if (!e) break;
      aceitos.push(e.data);
    }
    const datas = [0, 1, 2, 3].map(i => aceitos[i] ? Utilities.formatDate(aceitos[i], 'America/Sao_Paulo', 'dd/MM/yyyy') : '');
    const situacao = aceitos.length === 4 ? 'CONCLUIU' : 'Em andamento (' + aceitos.length + ' de 4)';
    saida.push([email].concat(datas, [situacao, aceitos.length === 4 ? 'Compra há até 60 dias e sem reembolso?' : '']));
  });

  const aba = ss.getSheetByName('Situação') || ss.insertSheet('Situação');
  aba.clear();
  aba.getRange(1, 1, saida.length, saida[0].length).setValues(saida);
  aba.getRange(1, 1, 1, saida[0].length).setFontWeight('bold');
  aba.setFrozenRows(1);
}
