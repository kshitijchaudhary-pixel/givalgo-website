/**
 * Funder Match Report preview requests → Google Sheet.
 *
 * A Google Apps Script web app bound to the requests spreadsheet. The form on
 * givalgo.ai/for/nonprofits/ POSTs each request here, form-encoded; this
 * appends a row to the "Requests" tab, emails the people in NOTIFY, and
 * answers {"ok": true}. Setup and deploy steps: build/nonprofits/README.md.
 */

const REQUESTS_TAB = 'Requests';
const HEADERS = ['Submitted at', 'Full name', 'Work email', 'Organization', 'Source', 'Repeat request', 'Preview sent on'];
// Who hears about each request. Empty = the account that deployed the script.
const NOTIFY = ['nishant@givalgo.ai', 'kshitij@givalgo.ai'];
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function doPost(e) {
  const p = (e && e.parameter) || {};
  // Honeypot: the form hides a "website" field that only bots fill in. Say
  // yes so they move on, and write nothing.
  if (p.website) return json_({ ok: true });

  const name = clip_(p.full_name, 120);
  const email = clip_(p.email, 254).toLowerCase();
  const org = clip_(p.organization, 160);
  const source = clip_(p.source, 40) || 'for-nonprofits';
  if (name.length < 2 || org.length < 2 || !EMAIL_RE.test(email)) {
    return json_({ ok: false, error: 'invalid' });
  }

  let repeat = false;
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(15000)) return json_({ ok: false, error: 'busy' });
  try {
    const sheet = tab_(REQUESTS_TAB, HEADERS);
    repeat = column_(sheet, 3).has(email);
    sheet.appendRow([new Date(), cell_(name), cell_(email), cell_(org), cell_(source), repeat ? 'yes' : '', '']);
  } finally {
    lock.releaseLock();
  }

  // The row is saved; a failed notification must not fail the request.
  try {
    const to = NOTIFY.length ? NOTIFY.join(',') : Session.getEffectiveUser().getEmail();
    // Reply-to is the requester, so replying to the notification with the
    // PDF attached sends the preview straight to them.
    MailApp.sendEmail({
      to: to,
      replyTo: email,
      subject: 'Funder preview request: ' + org,
      body: 'Organization: ' + org + '\nName: ' + name + '\nWork email: ' + email +
        (repeat ? '\n\nThis email has asked before.' : '') +
        '\n\nReplying to this message goes to ' + email + '.' +
        '\nWhen the preview is sent, fill in "Preview sent on" in the sheet:\n' +
        SpreadsheetApp.getActiveSpreadsheet().getUrl(),
    });
  } catch (err) {
    console.error(err);
  }
  return json_({ ok: true });
}

// Opening the /exec URL in a browser is a quick "is it deployed?" check.
function doGet() {
  return json_({ ok: true, service: 'funder-preview-requests' });
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function clip_(v, max) {
  return String(v == null ? '' : v).replace(/\s+/g, ' ').trim().slice(0, max);
}

// A value starting with = + - @ would run as a formula in the sheet.
function cell_(v) {
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function tab_(name, headers) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(name);
  if (!sheet) sheet = ss.insertSheet(name);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(headers);
    sheet.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function column_(sheet, col) {
  const last = sheet.getLastRow();
  if (last < 2) return new Set();
  return new Set(sheet.getRange(2, col, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); }));
}
