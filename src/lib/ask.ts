/**
 * "Ask Claude": the question is saved in app_requests, then a scheduled task on
 * Rayane's Claude account is started. It reads the CRM and Gmail, writes the
 * answer back in the same row, and never sends anything to a client.
 */
export interface AppRequest {
  id: string;
  client_id: string | null;
  question: string;
  asked_by: string;
  asked_user_id: string;
  status: "waiting" | "done" | "failed";
  answer: string | null;
  created_at: string;
  done_at: string | null;
  notified_at: string | null;
}

/** After this, a question is shown as unanswered instead of waiting forever. */
export const TOO_LONG_MS = 12 * 60 * 1000;
export const REQUEST_ID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
