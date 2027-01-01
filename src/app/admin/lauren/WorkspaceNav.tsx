"use client";

import { useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { Calculator, Gem, House, Mail, Menu, Users, X } from "lucide-react";
import { turnOffAlerts } from "./alerts-client";

const TABS = [
  { href: "/admin/lauren", label: "Today", Icon: House },
  { href: "/admin/lauren/making", label: "In the making", Icon: Gem },
  { href: "/admin/lauren/drafts", label: "Drafts", Icon: Mail },
  { href: "/admin/lauren/clients", label: "Clients", Icon: Users },
  { href: "/admin/lauren/price", label: "Price", Icon: Calculator },
];

const item = "flex items-center min-h-12 px-4 text-base text-beto-black w-full text-left hover:bg-beto-offwhite";

export default function WorkspaceNav({ name, isOwner, drafts }: { name: string; isOwner: boolean; drafts: number }) {
  const pathname = usePathname();
  const router = useRouter();
  const [openOn, setOpenOn] = useState<string | null>(null);
  // The menu belongs to the page it was opened on: changing page closes it.
  const open = openOn === pathname;
  const active = (href: string) => (href === "/admin/lauren" ? pathname === href : pathname.startsWith(href));

  return (
    <>
      <header className="relative flex items-center justify-between mb-4 min-h-11">
        <p className="text-label text-beto-gold-dark">Beto Jewelry</p>
        <button
          type="button"
          aria-expanded={open}
          aria-controls="workspace-menu"
          aria-label={open ? "Close menu" : "Menu"}
          onClick={() => setOpenOn(open ? null : pathname)}
          className="w-11 h-11 -mr-2.5 flex items-center justify-center text-beto-black"
        >
          {open ? <X size={22} strokeWidth={1.5} /> : <Menu size={22} strokeWidth={1.5} />}
        </button>
        {open && (
          <div id="workspace-menu" className="absolute right-0 top-full z-40 w-60 bg-beto-white border border-beto-gray-subtle shadow-lg divide-y divide-beto-gray-subtle">
            <p className="px-4 py-3 text-sm text-beto-gray-light">Signed in as {name}</p>
            <Link href="/admin/lauren/money" className={item}>Money</Link>
            <Link href="/admin/lauren/alerts" className={item}>Phone alerts</Link>
            {isOwner && <Link href="/admin/lauren/claude" className={item}>Connect Claude</Link>}
            {isOwner && <Link href="/admin/clients" className={item}>Full CRM</Link>}
            <button
              type="button"
              className={item}
              onClick={async () => {
                await turnOffAlerts();
                await fetch("/api/admin/logout", { method: "POST" });
                router.push("/admin/login");
                router.refresh();
              }}
            >
              Log out
            </button>
          </div>
        )}
      </header>

      <nav
        aria-label="Workspace"
        className="fixed inset-x-0 bottom-0 z-30 bg-beto-white border-t border-beto-gray-subtle"
        style={{ paddingBottom: "env(safe-area-inset-bottom)" }}
      >
        <div className="max-w-2xl mx-auto grid grid-cols-5">
          {TABS.map(({ href, label, Icon }) => {
            const on = active(href);
            const count = href.endsWith("/drafts") ? drafts : 0;
            return (
              <Link
                key={href}
                href={href}
                aria-current={on ? "page" : undefined}
                aria-label={count ? `${label}, ${count} waiting` : undefined}
                className={`flex flex-col items-center justify-center gap-1 h-16 text-[11px] leading-none ${on ? "text-beto-black font-medium" : "text-beto-gray-light"}`}
              >
                <span className="relative">
                  <Icon size={23} strokeWidth={on ? 1.9 : 1.4} aria-hidden />
                  {count > 0 && (
                    <span className="absolute -top-1.5 left-3.5 min-w-4.5 h-4.5 px-1 rounded-full bg-beto-gold-dark text-white text-[11px] font-medium flex items-center justify-center">
                      {count}
                    </span>
                  )}
                </span>
                {label}
              </Link>
            );
          })}
        </div>
      </nav>
    </>
  );
}
