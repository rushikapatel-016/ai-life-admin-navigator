
const API_BASE_URL = "http://127.0.0.1:8000";

// Backend health check
export async function checkBackendHealth() {
  const response = await fetch(`${API_BASE_URL}/health`);

  if (!response.ok) {
    throw new Error("Backend health check failed");
  }

  return response.json();
}

// Fetch opportunities with search and category filters
export async function getOpportunities(category = "", search = "") {
  const params = new URLSearchParams();

  if (category) {
    params.append("category", category);
  }

  if (search) {
    params.append("search", search);
  }

  const response = await fetch(
    `${API_BASE_URL}/opportunities/?${params.toString()}`
  );

  if (!response.ok) {
    throw new Error("Failed to fetch opportunities");
  }

  return response.json();
}

// Fetch a student profile
export async function getStudentProfile(profileId) {
  const response = await fetch(
    `${API_BASE_URL}/students/${encodeURIComponent(profileId)}`
  );

  if (!response.ok) {
    throw new Error("Failed to fetch student profile");
  }

  return response.json();
}

// Fetch student profile completeness
export async function getProfileCompleteness(profileId) {
  const response = await fetch(
    `${API_BASE_URL}/students/${encodeURIComponent(profileId)}/completeness`
  );

  if (!response.ok) {
    throw new Error("Failed to fetch profile completeness");
  }

  return response.json();
}

// Check eligibility for a specific opportunity
export async function checkEligibility(profileId, opportunityId) {
  const response = await fetch(
    `${API_BASE_URL}/eligibility/${encodeURIComponent(profileId)}/${encodeURIComponent(opportunityId)}`,
    {
      method: "POST",
      headers: {
        Accept: "application/json",
      },
    }
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to check eligibility"
    );
  }

  return response.json();
}
