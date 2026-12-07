// DataHive quickstart (Node 18+): create a job, wait, read every item.
// Set DATAHIVE_API_KEY first (https://datahive.mashrurrahman.com/dashboard/api-keys).
const BASE = "https://datahive-api.mashrurrahman.com/api/v1";
const headers = {
  Authorization: `Bearer \${process.env.DATAHIVE_API_KEY}`,
  "Content-Type": "application/json",
};

// Small job: wait for the result in the same request
const res = await fetch(`\${BASE}/jobs?wait=true`, {
  method: "POST",
  headers,
  body: JSON.stringify({ kind: "page_info", params: { url: "https://www.facebook.com/DailyProthomAlo" } }),
});
const job = await res.json();
if (!res.ok) throw new Error(`\${job.error.code}: \${job.error.message}`);

if (res.status === 202) {
  // Still running after ~25 s: poll GET /jobs/{id} (or use a webhook)
  console.log("queued as", job.id);
} else {
  console.log(job.status, job.items);
}
