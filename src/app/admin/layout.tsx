import type { Metadata } from "next";

export const metadata: Metadata = {
  robots: { index: false, follow: false },
  // Installable on a phone (Lauren's app). Here rather than on /admin/lauren
  // only: the login page is often the one on screen when it is installed.
  manifest: "/bureau.webmanifest",
  appleWebApp: { capable: true, title: "Beto", statusBarStyle: "default" },
};

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return children;
}
