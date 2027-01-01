import { redirect } from "next/navigation";
import { getAdminSession } from "@/lib/adminSession";
import { assistantSetup } from "@/lib/assistant";
import { PageTitle, panel } from "../parts";
import ConnectForm from "./ConnectForm";

export const metadata = { title: "Connect Claude" };

export default async function ClaudePage() {
  const session = await getAdminSession();
  if (session?.role !== "owner") redirect("/admin/lauren");
  const { url, token } = await assistantSetup();
  const task = url?.match(/trig_[A-Za-z0-9]+/)?.[0];

  return (
    <div className="space-y-5">
      <PageTitle sub={token ? "Connected. Paste a new token only if it stops answering." : "One time only, about 2 minutes, on a computer."}>Connect Claude</PageTitle>
      <ol className={`${panel} p-4 space-y-3 text-base text-beto-black list-decimal pl-9`}>
        <li>
          Open{" "}
          <a className="underline underline-offset-4 text-beto-gold-dark" href={task ? `https://claude.ai/code/routines/${task}` : "https://claude.ai/code/routines"} target="_blank" rel="noreferrer">
            the task &quot;Claude dans l&apos;app de Lauren&quot;
          </a>
          , then the menu next to its name, and Edit.
        </li>
        <li>In Connectors, make sure Gmail and Supabase are there. Add them if not, then save.</li>
        <li>In the Trigger row, tap + and choose API.</li>
        <li>Tap Generate token and copy it. It is shown only once.</li>
        <li>Paste it here. Never in a chat or an email.</li>
      </ol>
      <ConnectForm />
    </div>
  );
}
