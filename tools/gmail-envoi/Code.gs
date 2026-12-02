/**
 * Beto Jewelry — Envoi automatique des courriels de la file (gmail_draft_queue).
 *
 * Deuxième programme, à côté de celui qui crée les brouillons (il ne le remplace pas).
 * Il ne prend que les lignes que les agents ont marquées « mode = send », et seulement
 * quand la base le permet : du lundi au samedi, de 9 h à 20 h (heure de Montréal),
 * 15 envois par jour au maximum, Lauren en copie cachée (adresse gardée dans la base,
 * jamais ici). Si un envoi échoue, la ligne redevient un brouillon que Rayane relit.
 *
 * Les liens restent intacts : le message part en texte brut, tel quel, par l'API Gmail.
 *
 * Installation (une fois, environ 5 minutes) : voir README.md dans ce dossier.
 * Aucun secret dans ce fichier : les 3 réglages sont dans les « Propriétés du script ».
 */

var REGLAGES = ['SUPABASE_URL', 'SUPABASE_KEY', 'QUEUE_SECRET'];

/** À lancer une fois à la main : vérifie les réglages et crée le déclencheur (chaque minute). */
function installer() {
  lireReglages_();
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'envoyerFile') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('envoyerFile').timeBased().everyMinutes(1).create();
  Logger.log('Installé : envoyerFile tournera chaque minute.');
}

/** Lancé chaque minute par le déclencheur. */
function envoyerFile() {
  var verrou = LockService.getScriptLock();
  if (!verrou.tryLock(5000)) return;
  try {
    var lignes = rpc_('gmail_queue_claim_send', { p_limit: 5 }) || [];
    lignes.forEach(function (ligne) {
      try {
        var resultat = envoyer_(ligne);
        rpc_('gmail_queue_sent', { p_id: ligne.id, p_message_id: resultat.id, p_thread_id: resultat.threadId, p_error: null });
      } catch (e) {
        rpc_('gmail_queue_sent', { p_id: ligne.id, p_message_id: null, p_thread_id: null, p_error: String(e && e.message ? e.message : e) });
      }
    });
  } finally {
    verrou.releaseLock();
  }
}

/** Envoie une ligne. Répond dans le fil si reply_to_message_id est donné. */
function envoyer_(ligne) {
  if (!ligne.to_email || !ligne.subject || !ligne.body_text) throw new Error('ligne incomplète');
  var entetes = [];
  var threadId = null;

  if (ligne.reply_to_message_id) {
    var origine = Gmail.Users.Messages.get('me', ligne.reply_to_message_id, {
      format: 'metadata',
      metadataHeaders: ['Message-ID', 'Message-Id', 'References'],
    });
    threadId = origine.threadId;
    var messageId = entete_(origine, 'Message-ID');
    var references = entete_(origine, 'References');
    if (messageId) {
      entetes.push('In-Reply-To: ' + messageId);
      entetes.push('References: ' + (references ? references + ' ' : '') + messageId);
    }
  }

  var mime = [
    'To: ' + ligne.to_email,
    ligne.cc ? 'Cc: ' + ligne.cc : null,
    ligne.bcc ? 'Bcc: ' + ligne.bcc : null,
    'Subject: =?UTF-8?B?' + Utilities.base64Encode(ligne.subject, Utilities.Charset.UTF_8) + '?=',
  ]
    .concat(entetes)
    .concat([
      'MIME-Version: 1.0',
      'Content-Type: text/plain; charset=UTF-8',
      'Content-Transfer-Encoding: base64',
      '',
      Utilities.base64Encode(ligne.body_text, Utilities.Charset.UTF_8),
    ])
    .filter(function (l) { return l !== null; })
    .join('\r\n');

  var message = { raw: Utilities.base64EncodeWebSafe(Utilities.newBlob(mime).getBytes()) };
  if (threadId) message.threadId = threadId;
  var envoye = Gmail.Users.Messages.send(message, 'me');

  // Un brouillon remplacé par cet envoi ne doit jamais partir en double.
  if (ligne.replaces_draft_id) {
    try { Gmail.Users.Drafts.remove('me', ligne.replaces_draft_id); } catch (e) { /* déjà supprimé */ }
  }
  return { id: envoye.id, threadId: envoye.threadId };
}

function entete_(message, nom) {
  var liste = (message.payload && message.payload.headers) || [];
  for (var i = 0; i < liste.length; i++) {
    if (liste[i].name.toLowerCase() === nom.toLowerCase()) return liste[i].value;
  }
  return null;
}

function rpc_(fonction, parametres) {
  var r = lireReglages_();
  parametres.p_secret = r.QUEUE_SECRET;
  var reponse = UrlFetchApp.fetch(r.SUPABASE_URL.replace(/\/$/, '') + '/rest/v1/rpc/' + fonction, {
    method: 'post',
    contentType: 'application/json',
    headers: { apikey: r.SUPABASE_KEY, Authorization: 'Bearer ' + r.SUPABASE_KEY },
    payload: JSON.stringify(parametres),
    muteHttpExceptions: true,
  });
  var code = reponse.getResponseCode();
  var texte = reponse.getContentText();
  if (code >= 300) throw new Error('Supabase ' + fonction + ' : ' + code + ' ' + texte.slice(0, 200));
  return texte ? JSON.parse(texte) : null;
}

function lireReglages_() {
  var proprietes = PropertiesService.getScriptProperties();
  var r = {};
  REGLAGES.forEach(function (nom) {
    r[nom] = proprietes.getProperty(nom);
    if (!r[nom]) throw new Error('Réglage manquant : ' + nom + ' (Paramètres du projet → Propriétés du script)');
  });
  return r;
}
