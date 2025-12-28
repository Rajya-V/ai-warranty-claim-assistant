const API_BASE = "http://127.0.0.1:8000/api";

export async function fetchClaims() {
  const res = await fetch(`${API_BASE}/admin/claims`);
  return res.json();
}

export async function updateClaimStatus(claimId, status) {
  await fetch(
    `${API_BASE}/admin/claims/${claimId}/status?status=${status}`,
    { method: "POST" }
  );
}
