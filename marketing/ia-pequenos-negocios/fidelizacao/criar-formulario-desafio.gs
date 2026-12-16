/**
 * Cria o formulário do Desafio 30 Dias e a planilha de respostas na sua conta Google.
 *
 * Como usar:
 * 1. Acesse script.google.com (logado na conta Google do negócio) e clique em "Novo projeto".
 * 2. Apague o conteúdo do editor, cole este arquivo inteiro e salve.
 * 3. Troque o LINK_PRIVACIDADE abaixo pelo endereço da sua política de privacidade.
 * 4. Selecione a função criarFormularioDesafio e clique em "Executar". Autorize o acesso quando o Google pedir.
 * 5. Os links do formulário e da planilha aparecem no "Registro de execução".
 */
const LINK_PRIVACIDADE = 'https://SEU-SITE/privacidade.html';
const SEMANAS = [
  [
    "Montar a planilha do painel de 5 números (capítulo 3).",
    "Anotar os números da semana sem mudar nada.",
    "Escrever a ficha do negócio (capítulo 2).",
    "Escolher a ferramenta de IA principal e criar a conta."
  ],
  [
    "Listar as 10 perguntas mais frequentes e gerar as respostas",
    "Revisar e cadastrar as respostas rápidas no WhatsApp Business",
    "Configurar saudação e ausência; revisar o catálogo",
    "Criar o modelo de orçamento e as 3 mensagens de acompanhamento",
    "Criar etiquetas e acompanhar todos os orçamentos parados da semana"
  ],
  [
    "Completar o Perfil da Empresa no Google (descrição, horários, fotos)",
    "Responder todas as avaliações pendentes",
    "Analisar avaliações suas e de concorrentes",
    "Gerar o calendário de posts do mês",
    "Gravar 2 vídeos curtos a partir dos roteiros"
  ],
  [
    "Criar 5 ideias de combo e escolher 1 para testar",
    "Treinar as frases de oferta complementar (com a equipe, se houver)",
    "Montar a lista de clientes para lembrete e as mensagens",
    "Ativar o pós-venda com pedido de avaliação",
    "Criar as regras do programa de indicação"
  ],
  [
    "Montar a planilha de caixa",
    "Calcular o preço real de 3 produtos/serviços principais",
    "Revisar privacidade: configurações da ferramenta e lista de contatos",
    "Comparar o painel da semana 0 com a semana 4",
    "Decidir: o que manter, o que ajustar, o que cortar, e qual o próximo teste"
  ]
];
const TEMAS = ["Semana 0 · linha de base", "Semana 1 · atendimento", "Semana 2 · atrair clientes", "Semana 3 · vender mais", "Semana 4 · gestão e ajuste"];

function criarFormularioDesafio() {
  const form = FormApp.create('Desafio 30 Dias — registro semanal');
  form.setDescription(
    'Envie um registro por semana (semana 0 a 4) em até 60 dias depois da compra. ' +
    'Quem envia os 5 registros ganha acesso gratuito ao Nível 2.\n\n' +
    'Não informe dados dos seus clientes. Seus dados são usados só para acompanhar o desafio e liberar o prêmio. ' +
    'Política de privacidade: ' + LINK_PRIVACIDADE);
  form.setConfirmationMessage('Registro recebido! Continue seguindo o plano. Quando enviar o registro 4, o Nível 2 é liberado em até 5 dias úteis no e-mail da compra.');
  form.setProgressBar(true);

  form.addTextItem()
    .setTitle('E-mail usado na compra')
    .setHelpText('É por ele que identificamos sua participação.')
    .setRequired(true)
    .setValidation(FormApp.createTextValidation().requireTextIsEmail().build());

  const qual = form.addMultipleChoiceItem()
    .setTitle('Qual registro você está enviando?')
    .setRequired(true);

  const paginas = [];
  for (let s = 0; s <= 4; s++) {
    const pagina = form.addPageBreakItem().setTitle('Registro ' + s + ' — ' + TEMAS[s]);
    paginas.push(pagina);
    form.addCheckboxItem()
      .setTitle('Tarefas concluídas nesta semana')
      .setChoiceValues(SEMANAS[s])
      .setRequired(true);
    form.addParagraphTextItem()
      .setTitle('Números do seu painel nesta semana (opcional)')
      .setHelpText('Pode colar os valores ou só a variação em porcentagem. Não informe dados de clientes.');
    if (s === 4) {
      form.addParagraphTextItem()
        .setTitle('Em até 3 linhas: o que mudou no seu negócio e o que você aprendeu?')
        .setRequired(true);
    }
  }

  const final = form.addPageBreakItem().setTitle('Depoimento (opcional)');
  form.addMultipleChoiceItem()
    .setTitle('Autorizo usar meu relato como depoimento, com meu primeiro nome e tipo de negócio')
    .setHelpText('Opcional. Você pode retirar a autorização a qualquer momento.')
    .setChoiceValues(['Sim, autorizo', 'Não autorizo']);

  // No Google Forms, o salto definido numa quebra de página vale para a seção ANTERIOR a ela.
  // Assim, os registros 0 a 3 pulam direto para o depoimento; o registro 4 já segue para ele.
  for (let s = 1; s <= 4; s++) paginas[s].setGoToPage(final);
  qual.setChoices(paginas.map((p, s) => qual.createChoice(String(s), p)));

  const planilha = SpreadsheetApp.create('Desafio 30 Dias — respostas');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, planilha.getId());

  Logger.log('Formulário (envie este link aos compradores): ' + form.getPublishedUrl());
  Logger.log('Editar formulário: ' + form.getEditUrl());
  Logger.log('Planilha de respostas: ' + planilha.getUrl());
}
