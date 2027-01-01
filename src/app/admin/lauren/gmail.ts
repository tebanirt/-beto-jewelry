import { isIOS } from "./alerts-client";

/** Always the company's mailbox, never a personal one. */
const ACCOUNT = "betojewlz@gmail.com";

export function openGmailDrafts() {
  window.location.href = isIOS() ? "googlegmail://" : `https://mail.google.com/mail/?authuser=${ACCOUNT}#drafts`;
}

export function composeInGmail(to: string) {
  const q = encodeURIComponent(to);
  window.location.href = isIOS() ? `googlegmail:///co?to=${q}` : `https://mail.google.com/mail/?authuser=${ACCOUNT}&view=cm&fs=1&to=${q}`;
}
