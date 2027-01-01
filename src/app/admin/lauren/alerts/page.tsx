import Alerts from "../Alerts";
import { PageTitle } from "../parts";

export const metadata = { title: "Phone alerts" };

export default function AlertsPage() {
  return (
    <div className="space-y-5">
      <PageTitle>Phone alerts</PageTitle>
      <Alerts />
      <ul className="text-sm text-beto-gray space-y-2 list-disc pl-5">
        <li>A draft waits more than 2 minutes: one alert, with the client&apos;s name.</li>
        <li>Still there 3 hours later: one reminder.</li>
        <li>At 8:30 every morning: your day in one line.</li>
      </ul>
    </div>
  );
}
