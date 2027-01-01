/**
 * Beto Jewelry : ajout au programme Gmail de betojewlz@gmail.com.
 *
 * À coller dans un NOUVEAU fichier du même projet (script.google.com), à côté
 * du code existant, puis lancer UNE fois la fonction « installerApp ».
 * Il se sert du secret déjà présent dans l'autre fichier (QUEUE_SECRET).
 *
 * Chaque minute :
 *  1. crée les brouillons en attente (comme avant, mais chaque minute) ;
 *  2. dit à l'app de Lauren quels brouillons attendent dans Gmail ;
 *  3. envoie SEULEMENT le brouillon que Lauren a lu et approuvé avec « Send » ;
 *  4. toutes les 10 minutes, lit les rendez-vous des 45 prochains jours.
 */
var APP_URL = 'https://betojewelry.com/api/app/sync';

function installerApp() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    var f = t.getHandlerFunction();
    if (f === 'traiterFile' || f === 'chaqueMinute') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('chaqueMinute').timeBased().everyMinutes(1).create();
  synchroApp_(true);
  Logger.log('App de Lauren connectée.');
}

function chaqueMinute() {
  // Deux passages en même temps enverraient deux fois la même chose.
  var verrou = LockService.getScriptLock();
  if (!verrou.tryLock(1000)) return;
  try {
    try { traiterFile(); } catch (e) { console.error('traiterFile : ' + e); }
    var heure = Number(Utilities.formatDate(new Date(), 'America/Toronto', 'H'));
    var minute = Number(Utilities.formatDate(new Date(), 'America/Toronto', 'm'));
    // La nuit, un passage toutes les 10 minutes suffit (temps gratuit limité par Google).
    if ((heure >= 7 && heure < 23) || minute % 10 === 0) synchroApp_(minute % 10 === 0);
  } finally {
    verrou.releaseLock();
  }
}

function synchroApp_(avecAgenda) {
  var parId = {};
  var liste = GmailApp.getDrafts().map(function (d) {
    parId[d.getId()] = d;
    return { id: d.getId(), m: d.getMessageId() };
  });
  var demande = { drafts: liste };
  if (avecAgenda) demande.events = rendezVous_();
  var reponse = appelApp_(demande);
  if (!reponse.need.length && !reponse.send.length) return;

  var suite = { details: [], sent: [] };
  reponse.send.forEach(function (s) {
    try {
      var d = parId[s.id];
      if (!d || d.getMessageId() !== s.m) throw new Error('changed');
      d.send();
      suite.sent.push({ id: s.id, ok: true });
    } catch (e) {
      suite.sent.push({ id: s.id, ok: false, error: String((e && e.message) || e).slice(0, 200) });
    }
  });
  // 20 à la fois : le reste passe à la minute suivante.
  reponse.need.slice(0, 20).forEach(function (id) {
    try { suite.details.push(detail_(parId[id])); } catch (e) { console.error('brouillon ' + id + ' : ' + e); }
  });
  appelApp_(suite);
}

function detail_(brouillon) {
  var msg = brouillon.getMessage();
  var a = String(msg.getTo() || '').split(/,(?=[^"]*(?:"[^"]*"[^"]*)*$)/)[0].trim();
  var adresse = a.match(/<([^>]+)>/);
  return {
    id: brouillon.getId(),
    m: brouillon.getMessageId(),
    to: adresse ? adresse[1] : a,
    name: adresse ? a.replace(/<[^>]+>/, '').replace(/"/g, '').trim() : '',
    subject: msg.getSubject(),
    body: msg.getPlainBody().slice(0, 20000),
    files: msg.getAttachments({ includeInlineImages: false }).map(function (f) { return f.getName(); }),
    at: msg.getDate().toISOString()
  };
}

function rendezVous_() {
  var maintenant = new Date();
  var fin = new Date(maintenant.getTime() + 45 * 24 * 3600 * 1000);
  return CalendarApp.getDefaultCalendar().getEvents(maintenant, fin).filter(function (e) {
    return !e.isAllDayEvent();
  }).slice(0, 150).map(function (e) {
    return {
      id: e.getId() + '|' + e.getStartTime().getTime(),
      title: e.getTitle(),
      start: e.getStartTime().toISOString(),
      end: e.getEndTime().toISOString(),
      place: e.getLocation(),
      guests: e.getGuestList().map(function (g) { return g.getEmail(); }),
      note: String(e.getDescription() || '').slice(0, 1500)
    };
  });
}

function appelApp_(donnees) {
  var r = UrlFetchApp.fetch(APP_URL, {
    method: 'post',
    contentType: 'application/json',
    headers: { 'x-beto-secret': QUEUE_SECRET },
    payload: JSON.stringify(donnees),
    muteHttpExceptions: true
  });
  if (r.getResponseCode() >= 300) throw new Error('App ' + r.getResponseCode() + ' : ' + r.getContentText().slice(0, 300));
  return JSON.parse(r.getContentText());
}
