const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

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

// Fetch freshness state for a specific opportunity (M4)
export async function getOpportunityFreshness(opportunityId) {
  const response = await fetch(
    `${API_BASE_URL}/opportunities/${encodeURIComponent(opportunityId)}/freshness`
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to fetch opportunity freshness"
    );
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

// Save an opportunity to a student's application tracker
export async function saveApplication(profileId, opportunityId) {
  const response = await fetch(`${API_BASE_URL}/applications/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify({
      student_profile_id: profileId,
      opportunity_id: opportunityId,
    }),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to save application"
    );
  }

  return response.json();
}

// Fetch all applications tracked by a student
export async function getStudentApplications(profileId) {
  const response = await fetch(
    `${API_BASE_URL}/applications/student/${encodeURIComponent(profileId)}`
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to fetch applications"
    );
  }

  return response.json();
}

// Update application status and notes
export async function updateApplication(applicationId, updates) {
  const response = await fetch(
    `${API_BASE_URL}/applications/${encodeURIComponent(applicationId)}`,
    {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
      },
      body: JSON.stringify(updates),
    }
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to update application"
    );
  }

  return response.json();
}

// Remove an application from the tracker
export async function deleteApplication(applicationId) {
  const response = await fetch(
    `${API_BASE_URL}/applications/${encodeURIComponent(applicationId)}`,
    {
      method: "DELETE",
    }
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to delete application"
    );
  }

  return true;
}

// Generate basic AI guidance for a student and opportunity (M5)
export async function getAIGuidance(profileId, opportunityId) {
  const response = await fetch(
    `${API_BASE_URL}/ai-guidance/${encodeURIComponent(profileId)}/${encodeURIComponent(opportunityId)}`,
    {
      headers: {
        Accept: "application/json",
      },
    }
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to generate AI guidance"
    );
  }

  return response.json();
}

// Fetch personalized student opportunity recommendations (M7)
export async function getRecommendations(profileId) {
  const response = await fetch(
    `${API_BASE_URL}/recommendations/${encodeURIComponent(profileId)}`
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      errorData?.detail || "Failed to fetch personalized recommendations"
    );
  }

  return response.json();
}