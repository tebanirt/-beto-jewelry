"use client";

import { Mail, MessageCircle, MessageSquare, Phone } from "lucide-react";
import { composeInGmail } from "../../gmail";

const btn = "flex flex-col items-center justify-center gap-1.5 min-h-16 bg-beto-white border border-beto-gray-subtle text-sm text-beto-black active:bg-beto-offwhite";

/** One tap to reach the client, only by the ways we really have. */
export default function ContactBar({ phone, email, messengerUrl }: { phone: string | null; email: string | null; messengerUrl: string | null }) {
  const number = phone?.replace(/[^\d+]/g, "");
  const count = [number, number, messengerUrl, email].filter(Boolean).length;
  if (count === 0) return <p className="bg-beto-white border border-beto-gray-subtle p-4 text-sm text-beto-gray">No phone, email or Messenger link yet. Add one below, under Client details.</p>;
  return (
    <div className="grid gap-2" style={{ gridTemplateColumns: `repeat(${count}, minmax(0, 1fr))` }}>
      {number && <a href={`tel:${number}`} className={btn}><Phone size={20} strokeWidth={1.5} aria-hidden />Call</a>}
      {number && <a href={`sms:${number}`} className={btn}><MessageSquare size={20} strokeWidth={1.5} aria-hidden />Text</a>}
      {messengerUrl && <a href={messengerUrl} target="_blank" rel="noreferrer" className={btn}><MessageCircle size={20} strokeWidth={1.5} aria-hidden />Messenger</a>}
      {email && <button type="button" onClick={() => composeInGmail(email)} className={btn}><Mail size={20} strokeWidth={1.5} aria-hidden />Email</button>}
    </div>
  );
}
