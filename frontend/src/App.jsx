
import { useEffect, useState } from "react";
import {
  checkBackendHealth,
  getOpportunities,
  getStudentProfile,
  getProfileCompleteness,
  checkEligibility,
  saveApplication,
  getStudentApplications,
  updateApplication,
  deleteApplication,
  getOpportunityFreshness,
  getAIGuidance,
  getRecommendations,
} from "./api";
import "./App.css";

const DEMO_PROFILE_ID = "student-demo-001";

const APPLICATION_STATUSES = [
  "saved",
  "preparing",
  "ready_to_apply",
  "submitted",
  "accepted",
  "rejected",
  "withdrawn",
];

const navigation = [
  "Dashboard",
  "Discover Opportunities",
  "My Profile",
  "Eligibility",
  "Applications",
  "Source Monitoring",
];

function formatStatus(status) {
  if (!status) return "Unknown";
  return status
    .replaceAll("_", " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function formatDateTime(value) {
  if (!value) return "Never";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? value : date.toLocaleString();
}

function AIGuidancePanel({ profileId, opportunity }) {
  const [guidance, setGuidance] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleGetGuidance() {
    setLoading(true);
    setError("");
    setGuidance(null);

    try {
      const result = await getAIGuidance(profileId, opportunity.id);
      setGuidance(result);
    } catch (err) {
      setError(err.message || "Unable to load guidance.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="panel" style={{ marginTop: "16px" }}>
      <div className="panel-heading">
        <div>
          <h2>Opportunity Guidance</h2>
          <p>
            Get practical suggestions based on your student profile and this
            opportunity.
          </p>
        </div>
        <span className="tag">M5 Basic Guidance</span>
      </div>

      <p className="panel-note">
        This feature currently uses rule-based guidance. An external AI provider
        is not connected yet.
      </p>

      <button
        className="nav-item active"
        onClick={handleGetGuidance}
        disabled={loading}
      >
        {loading ? "Generating Guidance..." : "Get Guidance"}
      </button>

      {error && <p className="error-message">{error}</p>}

      {guidance && (
        <div style={{ marginTop: "20px" }}>
          <h3>{guidance.opportunity_title}</h3>

          {guidance.missing_profile_information?.length > 0 && (
            <>
              <h4>Missing Profile Information</h4>
              <ul>
                {guidance.missing_profile_information.map((field, index) => (
                  <li key={index}>{formatStatus(field)}</li>
                ))}
              </ul>
            </>
          )}

          <h4>Suggestions</h4>

          {guidance.suggestions?.length > 0 ? (
            <ul>
              {guidance.suggestions.map((suggestion, index) => (
                <li key={index}>{suggestion}</li>
              ))}
            </ul>
          ) : (
            <p>No additional suggestions are available.</p>
          )}

          <p className="panel-note">
            {guidance.disclaimer ||
              "This guidance does not determine or guarantee eligibility. Verify opportunity details with the official provider."}
          </p>
        </div>
      )}
    </div>
  );
}

function RecommendationPanel({
  recommendations,
  loading,
  error,
  onSave,
  savingOpportunityId,
  applications,
}) {
  return (
    <section className="panel" style={{ marginTop: "20px" }}>
      <div className="panel-heading">
        <div>
          <h2>Personalized Recommendations</h2>
          <p>
            Opportunities ranked using your student profile and explainable
            matching rules.
          </p>
        </div>
        <span className="tag">M7 Recommendations</span>
      </div>

      <p className="panel-note">
        Match scores represent rule-based relevance, not the probability of
        acceptance. Eligibility must be confirmed against the provider's
        official requirements.
      </p>

      {loading && <p>Analyzing your profile and ranking opportunities...</p>}

      {error && <p className="error-message">{error}</p>}

      {!loading && !error && recommendations.length === 0 && (
        <div className="empty-state">
          <div className="empty-icon">✦</div>
          <h3>No recommendations available yet</h3>
          <p>
            Add opportunity records to the catalog to receive personalized
            recommendations.
          </p>
        </div>
      )}

      {!loading && recommendations.length > 0 && (
        <div className="opportunity-list">
          {recommendations.map((recommendation) => {
            const alreadyTracked = applications.some(
              (application) =>
                application.opportunity_id ===
                recommendation.opportunity_id
            );

            return (
              <article
                className="opportunity-card"
                key={recommendation.opportunity_id}
              >
                <div className="opportunity-card-header">
                  <div>
                    <span className="tag">
                      {formatStatus(recommendation.category)}
                    </span>

                    <h3>{recommendation.opportunity_title}</h3>

                    <p>
                      {recommendation.provider || "Provider not specified"}
                    </p>
                  </div>

                  {recommendation.is_demo && (
                    <span className="demo-badge">DEMO DATA</span>
                  )}
                </div>

                <div className="stats-grid">
                  <div className="stat-card">
                    <span>Match Score</span>
                    <h2>{recommendation.match_score}/100</h2>
                    <p>Rule-based relevance score</p>
                  </div>

                  <div className="stat-card">
                    <span>Eligibility</span>
                    <h2>
                      {formatStatus(recommendation.eligibility_status)}
                    </h2>
                    <p>Based on available criteria</p>
                  </div>

                  <div className="stat-card">
                    <span>Profile Completion</span>
                    <h2>
                      {recommendation.profile_completeness
                        ?.completeness_percentage ?? 0}%
                    </h2>
                    <p>
                      {recommendation.profile_completeness?.is_complete
                        ? "Profile complete"
                        : "Some information is missing"}
                    </p>
                  </div>
                </div>

                {recommendation.description && (
                  <p>{recommendation.description}</p>
                )}

                <div className="opportunity-details">
                  <span>
                    Location: {recommendation.location || "Not specified"}
                  </span>

                  <span>
                    Deadline: {recommendation.deadline || "Not specified"}
                  </span>

                  <span>
                    Funding: {recommendation.funding_amount || "Not specified"}
                  </span>
                </div>

                <h4>Why This Opportunity Matches</h4>

                {recommendation.match_explanations?.length > 0 ? (
                  <ul>
                    {recommendation.match_explanations.map(
                      (explanation, index) => (
                        <li key={index}>{explanation}</li>
                      )
                    )}
                  </ul>
                ) : (
                  <p>No additional match explanations are available.</p>
                )}

                <h4>Eligibility Details</h4>

                {recommendation.eligibility_details?.failed_requirements
                  ?.length > 0 && (
                  <>
                    <strong>Failed Requirements</strong>
                    <ul>
                      {recommendation.eligibility_details.failed_requirements.map(
                        (item, index) => (
                          <li key={index}>
                            {typeof item === "string"
                              ? item
                              : JSON.stringify(item)}
                          </li>
                        )
                      )}
                    </ul>
                  </>
                )}

                {recommendation.eligibility_details?.missing_information
                  ?.length > 0 && (
                  <>
                    <strong>Missing Information</strong>
                    <ul>
                      {recommendation.eligibility_details.missing_information.map(
                        (item, index) => (
                          <li key={index}>
                            {typeof item === "string"
                              ? formatStatus(item)
                              : JSON.stringify(item)}
                          </li>
                        )
                      )}
                    </ul>
                  </>
                )}

                {recommendation.eligibility_details?.uncertain_requirements
                  ?.length > 0 && (
                  <>
                    <strong>Uncertain Requirements</strong>
                    <ul>
                      {recommendation.eligibility_details.uncertain_requirements.map(
                        (item, index) => (
                          <li key={index}>
                            {typeof item === "string"
                              ? item
                              : JSON.stringify(item)}
                          </li>
                        )
                      )}
                    </ul>
                  </>
                )}

                <h4>Readiness Suggestions</h4>

                {recommendation.readiness_suggestions?.length > 0 ? (
                  <ul>
                    {recommendation.readiness_suggestions.map(
                      (suggestion, index) => (
                        <li key={index}>{suggestion}</li>
                      )
                    )}
                  </ul>
                ) : (
                  <p>No additional readiness suggestions are available.</p>
                )}

                <p>
                  <strong>Verification Status:</strong>{" "}
                  {formatStatus(recommendation.verification_status)}
                </p>

                {recommendation.is_demo && (
                  <p className="panel-note">
                    This is fictional demo data. Do not treat it as a verified
                    real opportunity.
                  </p>
                )}

                {recommendation.disclaimer && (
                  <p className="panel-note">{recommendation.disclaimer}</p>
                )}

                <div className="tracker-action">
                  <button
                    className="nav-item active"
                    disabled={
                      alreadyTracked ||
                      savingOpportunityId === recommendation.opportunity_id
                    }
                    onClick={() =>
                      onSave(recommendation.opportunity_id)
                    }
                  >
                    {alreadyTracked
                      ? "Already Tracked"
                      : savingOpportunityId === recommendation.opportunity_id
                        ? "Saving..."
                        : "Save to Applications"}
                  </button>
                </div>
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [activePage, setActivePage] = useState("Dashboard");

  const [opportunities, setOpportunities] = useState([]);
  const [totalOpportunities, setTotalOpportunities] = useState(0);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [studentProfile, setStudentProfile] = useState(null);
  const [profileCompleteness, setProfileCompleteness] = useState(null);
  const [profileLoading, setProfileLoading] = useState(false);
  const [profileError, setProfileError] = useState("");

  const [selectedOpportunity, setSelectedOpportunity] = useState("");
  const [eligibilityResult, setEligibilityResult] = useState(null);
  const [eligibilityLoading, setEligibilityLoading] = useState(false);
  const [eligibilityError, setEligibilityError] = useState("");

  const [applications, setApplications] = useState([]);
  const [applicationsLoading, setApplicationsLoading] = useState(false);
  const [applicationsError, setApplicationsError] = useState("");
  const [applicationActionError, setApplicationActionError] = useState("");
  const [savingOpportunityId, setSavingOpportunityId] = useState("");
  const [updatingApplicationId, setUpdatingApplicationId] = useState("");
  const [deletingApplicationId, setDeletingApplicationId] = useState("");
  const [applicationNotes, setApplicationNotes] = useState({});

  const [freshnessRecords, setFreshnessRecords] = useState([]);
  const [freshnessLoading, setFreshnessLoading] = useState(false);
  const [freshnessError, setFreshnessError] = useState("");

  const [recommendations, setRecommendations] = useState([]);
  const [recommendationsLoading, setRecommendationsLoading] =
    useState(false);
  const [recommendationsError, setRecommendationsError] = useState("");

  useEffect(() => {
    checkBackendHealth()
      .then(() => setBackendStatus("Connected"))
      .catch(() => setBackendStatus("Disconnected"));
  }, []);

  useEffect(() => {
    let cancelled = false;

    async function loadOpportunities() {
      setLoading(true);
      setError("");

      try {
        const data = await getOpportunities(category, search);
        const opportunityList = Array.isArray(data)
          ? data
          : Array.isArray(data.opportunities)
            ? data.opportunities
            : [];

        const opportunityTotal =
          !Array.isArray(data) && typeof data.total === "number"
            ? data.total
            : opportunityList.length;

        if (!cancelled) {
          setOpportunities(opportunityList);
          setTotalOpportunities(opportunityTotal);
        }
      } catch {
        if (!cancelled) {
          setError("Unable to load opportunities. Please check the backend.");
        }
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    loadOpportunities();

    return () => {
      cancelled = true;
    };
  }, [category, search]);

  useEffect(() => {
    if (
      activePage !== "My Profile" &&
      activePage !== "Dashboard" &&
      activePage !== "Eligibility"
    ) {
      return;
    }

    let cancelled = false;

    async function loadStudentProfile() {
      setProfileLoading(true);
      setProfileError("");

      try {
        const [profile, completeness] = await Promise.all([
          getStudentProfile(DEMO_PROFILE_ID),
          getProfileCompleteness(DEMO_PROFILE_ID),
        ]);

        if (!cancelled) {
          setStudentProfile(profile);
          setProfileCompleteness(completeness);
        }
      } catch {
        if (!cancelled) {
          setProfileError(
            "Unable to load student profile. Please check the backend and demo profile."
          );
        }
      } finally {
        if (!cancelled) setProfileLoading(false);
      }
    }

    loadStudentProfile();

    return () => {
      cancelled = true;
    };
  }, [activePage]);

  useEffect(() => {
    if (activePage !== "Dashboard") return;

    let cancelled = false;

    async function loadRecommendations() {
      setRecommendationsLoading(true);
      setRecommendationsError("");

      try {
        const data = await getRecommendations(DEMO_PROFILE_ID);
        const recommendationList = Array.isArray(data.recommendations)
          ? data.recommendations
          : [];

        if (!cancelled) {
          setRecommendations(recommendationList);
        }
      } catch (err) {
        if (!cancelled) {
          setRecommendationsError(
            err.message || "Unable to load personalized recommendations."
          );
        }
      } finally {
        if (!cancelled) {
          setRecommendationsLoading(false);
        }
      }
    }

    loadRecommendations();

    return () => {
      cancelled = true;
    };
  }, [activePage]);

  useEffect(() => {
    if (activePage !== "Applications" && activePage !== "Dashboard") return;

    let cancelled = false;

    async function loadApplications() {
      setApplicationsLoading(true);
      setApplicationsError("");

      try {
        const data = await getStudentApplications(DEMO_PROFILE_ID);
        const applicationList = Array.isArray(data)
          ? data
          : Array.isArray(data.applications)
            ? data.applications
            : [];

        if (!cancelled) {
          setApplications(applicationList);

          setApplicationNotes((previousNotes) => {
            const updatedNotes = { ...previousNotes };

            applicationList.forEach((application) => {
              if (updatedNotes[application.id] === undefined) {
                updatedNotes[application.id] = application.notes || "";
              }
            });

            return updatedNotes;
          });
        }
      } catch {
        if (!cancelled) {
          setApplicationsError(
            "Unable to load applications. Please check the backend and demo student profile."
          );
        }
      } finally {
        if (!cancelled) setApplicationsLoading(false);
      }
    }

    loadApplications();

    return () => {
      cancelled = true;
    };
  }, [activePage]);

  useEffect(() => {
    if (activePage !== "Source Monitoring") return;

    let cancelled = false;

    async function loadFreshnessRecords() {
      setFreshnessLoading(true);
      setFreshnessError("");

      if (opportunities.length === 0) {
        setFreshnessRecords([]);
        setFreshnessLoading(false);
        return;
      }

      const records = await Promise.all(
        opportunities.map(async (opportunity) => {
          try {
            const freshness = await getOpportunityFreshness(opportunity.id);

            return {
              ...opportunity,
              freshness,
              freshnessError: "",
            };
          } catch (err) {
            return {
              ...opportunity,
              freshness: null,
              freshnessError:
                err.message || "Unable to load freshness information.",
            };
          }
        })
      );

      if (!cancelled) {
        setFreshnessRecords(records);
        setFreshnessLoading(false);
      }
    }

    loadFreshnessRecords().catch(() => {
      if (!cancelled) {
        setFreshnessError(
          "Unable to load source monitoring data. Check the backend connection."
        );
        setFreshnessLoading(false);
      }
    });

    return () => {
      cancelled = true;
    };
  }, [activePage, opportunities]);

  async function refreshApplications() {
    setApplicationsError("");

    try {
      const data = await getStudentApplications(DEMO_PROFILE_ID);

      const applicationList = Array.isArray(data)
        ? data
        : Array.isArray(data.applications)
          ? data.applications
          : [];

      setApplications(applicationList);

      setApplicationNotes((previousNotes) => {
        const updatedNotes = { ...previousNotes };

        applicationList.forEach((application) => {
          updatedNotes[application.id] = application.notes || "";
        });

        return updatedNotes;
      });
    } catch {
      setApplicationsError(
        "Unable to refresh applications. Please check the backend."
      );
    }
  }

  async function handleSaveApplication(opportunityId) {
    setSavingOpportunityId(opportunityId);
    setApplicationActionError("");

    try {
      await saveApplication(DEMO_PROFILE_ID, opportunityId);
      await refreshApplications();
      setActivePage("Applications");
    } catch (err) {
      setApplicationActionError(
        err.message || "Unable to save this opportunity."
      );
    } finally {
      setSavingOpportunityId("");
    }
  }

  async function handleUpdateApplication(applicationId) {
    setUpdatingApplicationId(applicationId);
    setApplicationActionError("");

    const currentApplication = applications.find(
      (application) => application.id === applicationId
    );

    if (!currentApplication) {
      setApplicationActionError("Application not found in the tracker.");
      setUpdatingApplicationId("");
      return;
    }

    try {
      await updateApplication(applicationId, {
        status: currentApplication.status,
        notes: applicationNotes[applicationId] || "",
      });

      await refreshApplications();
    } catch (err) {
      setApplicationActionError(
        err.message || "Unable to update this application."
      );
    } finally {
      setUpdatingApplicationId("");
    }
  }

  async function handleStatusChange(applicationId, newStatus) {
    setApplicationActionError("");
    setUpdatingApplicationId(applicationId);

    const currentApplication = applications.find(
      (application) => application.id === applicationId
    );

    if (!currentApplication) {
      setUpdatingApplicationId("");
      return;
    }

    try {
      await updateApplication(applicationId, {
        status: newStatus,
        notes: applicationNotes[applicationId] || "",
      });

      await refreshApplications();
    } catch (err) {
      setApplicationActionError(
        err.message || "Unable to update application status."
      );
    } finally {
      setUpdatingApplicationId("");
    }
  }

  async function handleDeleteApplication(applicationId) {
    if (
      !window.confirm(
        "Are you sure you want to remove this application from your tracker?"
      )
    ) {
      return;
    }

    setDeletingApplicationId(applicationId);
    setApplicationActionError("");

    try {
      await deleteApplication(applicationId);
      await refreshApplications();
    } catch (err) {
      setApplicationActionError(
        err.message || "Unable to delete this application."
      );
    } finally {
      setDeletingApplicationId("");
    }
  }

  async function handleEligibilityCheck() {
    if (!selectedOpportunity) {
      setEligibilityError("Please select an opportunity first.");
      return;
    }

    setEligibilityLoading(true);
    setEligibilityError("");
    setEligibilityResult(null);

    try {
      const result = await checkEligibility(
        DEMO_PROFILE_ID,
        selectedOpportunity
      );

      setEligibilityResult(result);
    } catch {
      setEligibilityError(
        "Unable to check eligibility. Please check the backend and profile."
      );
    } finally {
      setEligibilityLoading(false);
    }
  }

  function renderEligibilityStatus(status) {
    return status || "Status unavailable";
  }

  function getApplicationCount(status) {
    return applications.filter(
      (application) => application.status === status
    ).length;
  }

  const freshnessCount = (status) =>
    freshnessRecords.filter(
      (record) => record.freshness?.freshness === status
    ).length;

  const eligibleRecommendationCount = recommendations.filter(
    (recommendation) =>
      recommendation.eligibility_status === "Eligible"
  ).length;

  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">N</div>
          <div>
            <h2>Navigator</h2>
            <span>Student Intelligence</span>
          </div>
        </div>

        <p className="nav-label">WORKSPACE</p>

        <nav>
          {navigation.map((item) => (
            <button
              key={item}
              className={activePage === item ? "nav-item active" : "nav-item"}
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <div className="avatar">S</div>
          <div>
            <strong>Student Workspace</strong>
            <span>Personal Navigator</span>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace / {activePage}</span>
            <h1>{activePage}</h1>
          </div>

          <div className="system-status">
            <span
              className={
                backendStatus === "Connected"
                  ? "status-dot"
                  : "status-dot offline"
              }
            />
            Backend {backendStatus}
          </div>
        </header>

        {activePage === "Dashboard" && (
          <>
            <section className="welcome">
              <div>
                <span className="eyebrow">
                  YOUR NEXT OPPORTUNITY STARTS HERE
                </span>
                <h2>Build your future with clarity.</h2>
                <p>
                  Discover opportunities, understand your eligibility, and
                  manage your applications in one place.
                </p>
                <button
                  className="nav-item active"
                  onClick={() => setActivePage("Discover Opportunities")}
                >
                  Explore Opportunities
                </button>
              </div>

              <div className="welcome-symbol">✦</div>
            </section>

            <section className="stats-grid">
              <div className="stat-card">
                <span>Opportunities Found</span>
                <h2>{totalOpportunities}</h2>
                <p>Available in the catalog</p>
              </div>

              <div className="stat-card">
                <span>Eligible Recommendations</span>
                <h2>{eligibleRecommendationCount}</h2>
                <p>Ranked opportunities currently marked eligible</p>
              </div>

              <div className="stat-card">
                <span>Applications Tracked</span>
                <h2>{applications.length}</h2>
                <p>Saved in your application tracker</p>
              </div>

              <div className="stat-card">
                <span>Profile Completion</span>
                <h2>{profileCompleteness?.completeness_percentage ?? 0}%</h2>
                <p>
                  {profileLoading
                    ? "Loading profile..."
                    : "Student profile completeness"}
                </p>
              </div>
            </section>

            <section className="content-grid">
              <div className="panel opportunities-panel">
                <div className="panel-heading">
                  <div>
                    <h2>Opportunity Discovery</h2>
                    <p>
                      Explore pathways for your academic and career growth.
                    </p>
                  </div>
                  <span className="tag">M1 Completed</span>
                </div>

                <div className="empty-state">
                  <div className="empty-icon">⌕</div>
                  <h3>Your catalog is now connected!</h3>
                  <p>
                    Opportunities are retrieved from the backend. Open Discover
                    Opportunities to explore the catalog.
                  </p>
                  <button
                    className="nav-item active"
                    onClick={() => setActivePage("Discover Opportunities")}
                  >
                    Discover Now
                  </button>
                </div>
              </div>

              <div className="panel">
                <div className="panel-heading">
                  <div>
                    <h2>Application Overview</h2>
                    <p>Keep track of your progress.</p>
                  </div>
                  <span className="tag">M3</span>
                </div>

                {applicationsLoading && <p>Loading application tracker...</p>}
                {applicationsError && (
                  <p className="error-message">{applicationsError}</p>
                )}

                {[
                  "saved",
                  "preparing",
                  "ready_to_apply",
                  "submitted",
                  "accepted",
                ].map((status) => (
                  <div className="application-row" key={status}>
                    <span>{formatStatus(status)}</span>
                    <strong>{getApplicationCount(status)}</strong>
                  </div>
                ))}

                <button
                  className="nav-item active"
                  onClick={() => setActivePage("Applications")}
                >
                  View Application Tracker
                </button>
              </div>
            </section>

            <RecommendationPanel
              recommendations={recommendations}
              loading={recommendationsLoading}
              error={recommendationsError}
              onSave={handleSaveApplication}
              savingOpportunityId={savingOpportunityId}
              applications={applications}
            />
          </>
        )}

        {activePage === "Discover Opportunities" && (
          <section className="panel">
            <div className="panel-heading">
              <div>
                <h2>Opportunity Catalog</h2>
                <p>
                  Search and explore opportunities available in your catalog.
                </p>
              </div>
              <span className="tag">{totalOpportunities} Found</span>
            </div>

            <div className="catalog-filters">
              <input
                type="text"
                placeholder="Search title or provider..."
                value={search}
                onChange={(event) => setSearch(event.target.value)}
              />

              <select
                value={category}
                onChange={(event) => setCategory(event.target.value)}
              >
                <option value="">All Categories</option>
                <option value="scholarship">Scholarships</option>
                <option value="internship">Internships</option>
                <option value="grant">Grants</option>
                <option value="competition">Competitions</option>
                <option value="educational_program">Educational Programs</option>
              </select>
            </div>

            {loading && <p>Loading opportunities...</p>}
            {error && <p className="error-message">{error}</p>}
            {applicationActionError && (
              <p className="error-message">{applicationActionError}</p>
            )}

            {!loading && !error && opportunities.length === 0 && (
              <div className="empty-state">
                <div className="empty-icon">⌕</div>
                <h3>No opportunities found</h3>
                <p>Try changing your search or category filter.</p>
              </div>
            )}

            <div className="opportunity-list">
              {opportunities.map((opportunity) => {
                const alreadyTracked = applications.some(
                  (application) =>
                    application.opportunity_id === opportunity.id
                );

                return (
                  <article className="opportunity-card" key={opportunity.id}>
                    <div className="opportunity-card-header">
                      <div>
                        <span className="tag">
                          {opportunity.category?.replaceAll("_", " ")}
                        </span>
                        <h3>{opportunity.title}</h3>
                        <p>{opportunity.provider || "Provider not specified"}</p>
                      </div>

                      {opportunity.is_demo && (
                        <span className="demo-badge">DEMO DATA</span>
                      )}
                    </div>

                    <p>{opportunity.description}</p>

                    <div className="opportunity-details">
                      <span>
                        Location: {opportunity.location || "Not specified"}
                      </span>
                      <span>
                        Deadline: {opportunity.deadline || "Not specified"}
                      </span>
                      <span>
                        Funding: {opportunity.funding_amount || "Not specified"}
                      </span>
                    </div>

                    <div>
                      <strong>Eligibility Criteria</strong>
                      <ul>
                        {(opportunity.eligibility_criteria || []).map(
                          (criterion, index) => (
                            <li key={index}>{criterion}</li>
                          )
                        )}
                      </ul>
                    </div>

                    <p>
                      Verification:{" "}
                      {opportunity.verification_status || "Not specified"}
                    </p>

                    {opportunity.source_url && (
                      <a
                        href={opportunity.source_url}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        View Source
                      </a>
                    )}

                    <div className="tracker-action">
                      <button
                        className="nav-item active"
                        disabled={
                          alreadyTracked ||
                          savingOpportunityId === opportunity.id
                        }
                        onClick={() => handleSaveApplication(opportunity.id)}
                      >
                        {alreadyTracked
                          ? "Already Tracked"
                          : savingOpportunityId === opportunity.id
                            ? "Saving..."
                            : "Save to Applications"}
                      </button>
                    </div>

                    <AIGuidancePanel
                      profileId={DEMO_PROFILE_ID}
                      opportunity={opportunity}
                    />
                  </article>
                );
              })}
            </div>
          </section>
        )}

        {activePage === "My Profile" && (
          <section className="panel">
            <div className="panel-heading">
              <div>
                <h2>Student Profile</h2>
                <p>
                  Your academic information used by the eligibility engine.
                </p>
              </div>
              <span className="tag">
                {profileCompleteness?.completeness_percentage ?? 0}% Complete
              </span>
            </div>

            {profileLoading && <p>Loading student profile...</p>}
            {profileError && <p className="error-message">{profileError}</p>}

            {studentProfile && (
              <>
                <div className="stats-grid">
                  <div className="stat-card">
                    <span>Completed Fields</span>
                    <h2>
                      {profileCompleteness?.completed_fields ?? 0}/
                      {profileCompleteness?.total_required_fields ?? 8}
                    </h2>
                  </div>

                  <div className="stat-card">
                    <span>Profile Status</span>
                    <h2>
                      {profileCompleteness?.is_complete
                        ? "Complete"
                        : "Incomplete"}
                    </h2>
                  </div>
                </div>

                <div className="opportunity-list">
                  <article className="opportunity-card">
                    <h3>{studentProfile.full_name}</h3>

                    {[
                      ["Country", studentProfile.country],
                      ["State", studentProfile.state],
                      ["Education Level", studentProfile.education_level],
                      ["Degree", studentProfile.degree],
                      ["Field of Study", studentProfile.field_of_study],
                      ["Institution", studentProfile.institution],
                      ["Current Year", studentProfile.current_year],
                      ["Graduation Year", studentProfile.graduation_year],
                      ["Academic Score", studentProfile.academic_score],
                      ["Score Type", studentProfile.academic_score_type],
                    ].map(([label, value]) => (
                      <p key={label}>
                        <strong>{label}:</strong> {value ?? "Not specified"}
                      </p>
                    ))}
                  </article>
                </div>

                <p className="panel-note">
                  This profile is currently a demo profile. Profile editing can
                  be added separately.
                </p>
              </>
            )}
          </section>
        )}

        {activePage === "Eligibility" && (
          <section className="panel">
            <div className="panel-heading">
              <div>
                <h2>Eligibility Checker</h2>
                <p>
                  Evaluate opportunity requirements against your student profile.
                </p>
              </div>
              <span className="tag">M2</span>
            </div>

            {profileError && <p className="error-message">{profileError}</p>}

            <div className="catalog-filters">
              <select
                value={selectedOpportunity}
                onChange={(event) => {
                  setSelectedOpportunity(event.target.value);
                  setEligibilityResult(null);
                  setEligibilityError("");
                }}
              >
                <option value="">Select an opportunity</option>
                {opportunities.map((opportunity) => (
                  <option key={opportunity.id} value={opportunity.id}>
                    {opportunity.title}
                  </option>
                ))}
              </select>

              <button
                className="nav-item active"
                onClick={handleEligibilityCheck}
                disabled={eligibilityLoading || !selectedOpportunity}
              >
                {eligibilityLoading ? "Checking..." : "Check Eligibility"}
              </button>
            </div>

            {eligibilityError && (
              <p className="error-message">{eligibilityError}</p>
            )}

            {eligibilityResult && (
              <article className="opportunity-card">
                <h3>Eligibility Result</h3>

                <p>
                  <strong>Opportunity:</strong>{" "}
                  {eligibilityResult.opportunity_title || selectedOpportunity}
                </p>

                <p>
                  <strong>Overall Status:</strong>{" "}
                  {renderEligibilityStatus(
                    eligibilityResult.eligibility_status ||
                      eligibilityResult.overall_status ||
                      eligibilityResult.status
                  )}
                </p>

                {[
                  [
                    "Requirement Evaluation",
                    eligibilityResult.requirement_results || [],
                    (item) =>
                      `${item.field || item.field_name || "Requirement"}: ${
                        item.status || item.result || "Evaluated"
                      }`,
                  ],
                  [
                    "Failed Requirements",
                    eligibilityResult.failed_requirements || [],
                    (item) =>
                      typeof item === "string" ? item : JSON.stringify(item),
                  ],
                  [
                    "Missing Information",
                    eligibilityResult.missing_information ||
                      eligibilityResult.missing_info ||
                      [],
                    (item) =>
                      typeof item === "string" ? item : JSON.stringify(item),
                  ],
                  [
                    "Uncertain Requirements",
                    eligibilityResult.uncertain_requirements || [],
                    (item) =>
                      typeof item === "string" ? item : JSON.stringify(item),
                  ],
                ].map(([heading, items, renderItem]) => (
                  <div key={heading}>
                    <h4>{heading}</h4>
                    <ul>
                      {items.map((item, index) => (
                        <li key={index}>{renderItem(item)}</li>
                      ))}
                    </ul>
                  </div>
                ))}
              </article>
            )}

            <p className="panel-note">
              Eligibility is evaluated using documented requirements. This
              checker does not submit applications or guarantee acceptance.
            </p>
          </section>
        )}

        {activePage === "Applications" && (
          <section className="panel">
            <div className="panel-heading">
              <div>
                <h2>Application Tracker</h2>
                <p>
                  Organize saved opportunities and monitor your application
                  progress.
                </p>
              </div>
              <span className="tag">{applications.length} Tracked</span>
            </div>

            {applicationsLoading && <p>Loading application tracker...</p>}
            {applicationsError && (
              <p className="error-message">{applicationsError}</p>
            )}
            {applicationActionError && (
              <p className="error-message">{applicationActionError}</p>
            )}

            {!applicationsLoading &&
              !applicationsError &&
              applications.length === 0 && (
                <div className="empty-state">
                  <div className="empty-icon">✦</div>
                  <h3>Your tracker is ready</h3>
                  <p>
                    You haven't saved any opportunities yet. Explore the catalog
                    and save opportunities here.
                  </p>
                  <button
                    className="nav-item active"
                    onClick={() => setActivePage("Discover Opportunities")}
                  >
                    Discover Opportunities
                  </button>
                </div>
              )}

            <div className="opportunity-list">
              {applications.map((application) => (
                <article className="opportunity-card" key={application.id}>
                  <div className="opportunity-card-header">
                    <div>
                      <span className="tag">
                        {formatStatus(application.status)}
                      </span>
                      <h3>
                        {application.opportunity_title ||
                          application.opportunity_id}
                      </h3>
                      <p>{application.provider || "Provider not specified"}</p>
                    </div>
                  </div>

                  <div className="opportunity-details">
                    <span>
                      Category:{" "}
                      {application.category
                        ? formatStatus(application.category)
                        : "Not specified"}
                    </span>
                    <span>
                      Deadline: {application.deadline || "Not specified"}
                    </span>
                    <span>
                      Saved:{" "}
                      {application.saved_at
                        ? new Date(application.saved_at).toLocaleDateString()
                        : "Not specified"}
                    </span>
                  </div>

                  <div className="tracker-form">
                    <label htmlFor={`status-${application.id}`}>
                      Application Status
                    </label>

                    <select
                      id={`status-${application.id}`}
                      value={application.status}
                      disabled={updatingApplicationId === application.id}
                      onChange={(event) =>
                        handleStatusChange(application.id, event.target.value)
                      }
                    >
                      {APPLICATION_STATUSES.map((status) => (
                        <option key={status} value={status}>
                          {formatStatus(status)}
                        </option>
                      ))}
                    </select>

                    <label htmlFor={`notes-${application.id}`}>Notes</label>

                    <textarea
                      id={`notes-${application.id}`}
                      rows="3"
                      placeholder="Add reminders, preparation notes, or application details..."
                      value={applicationNotes[application.id] || ""}
                      onChange={(event) =>
                        setApplicationNotes((previousNotes) => ({
                          ...previousNotes,
                          [application.id]: event.target.value,
                        }))
                      }
                    />

                    <div className="tracker-actions">
                      <button
                        className="nav-item active"
                        disabled={updatingApplicationId === application.id}
                        onClick={() =>
                          handleUpdateApplication(application.id)
                        }
                      >
                        {updatingApplicationId === application.id
                          ? "Updating..."
                          : "Save Notes"}
                      </button>

                      <button
                        className="nav-item"
                        disabled={deletingApplicationId === application.id}
                        onClick={() =>
                          handleDeleteApplication(application.id)
                        }
                      >
                        {deletingApplicationId === application.id
                          ? "Removing..."
                          : "Remove"}
                      </button>
                    </div>
                  </div>
                </article>
              ))}
            </div>

            <p className="panel-note">
              This tracker stores your progress locally through the project
              backend. It does not submit applications to external websites.
            </p>
          </section>
        )}

        {activePage === "Source Monitoring" && (
          <section className="panel">
            <div className="panel-heading">
              <div>
                <h2>Source Monitoring</h2>
                <p>
                  Review recorded freshness metadata for catalog opportunities.
                </p>
              </div>
              <span className="tag">M4 Operational Review</span>
            </div>

            <p className="panel-note">
              This page displays freshness records stored by the backend. It
              does not currently perform live website checks or independently
              verify opportunity content. Demo records are fictional and are
              shown for testing only.
            </p>

            <section className="stats-grid">
              <div className="stat-card">
                <span>Catalog Records</span>
                <h2>{freshnessRecords.length}</h2>
                <p>Records returned for monitoring</p>
              </div>

              <div className="stat-card">
                <span>Fresh</span>
                <h2>{freshnessCount("fresh")}</h2>
                <p>Within configured check interval</p>
              </div>

              <div className="stat-card">
                <span>Stale</span>
                <h2>{freshnessCount("stale")}</h2>
                <p>Past configured check interval</p>
              </div>

              <div className="stat-card">
                <span>Never Verified</span>
                <h2>{freshnessCount("never_verified")}</h2>
                <p>No successful verification timestamp</p>
              </div>
            </section>

            {freshnessLoading && (
              <p>Loading freshness information for catalog records...</p>
            )}
            {freshnessError && (
              <p className="error-message">{freshnessError}</p>
            )}

            {!freshnessLoading &&
              !freshnessError &&
              freshnessRecords.length === 0 && (
                <div className="empty-state">
                  <div className="empty-icon">·</div>
                  <h3>No source records to monitor</h3>
                  <p>
                    Opportunity records will appear here when they are available
                    in the catalog.
                  </p>
                </div>
              )}

            <div className="opportunity-list">
              {freshnessRecords.map((record) => {
                const state = record.freshness?.freshness || "unavailable";

                return (
                  <article className="opportunity-card" key={record.id}>
                    <div className="opportunity-card-header">
                      <div>
                        <span className="tag">
                          {formatStatus(record.category)}
                        </span>
                        <h3>{record.title}</h3>
                        <p>{record.provider || "Provider not specified"}</p>
                      </div>

                      {record.is_demo && (
                        <span className="demo-badge">DEMO DATA</span>
                      )}
                    </div>

                    <div className="opportunity-details">
                      <span>
                        Freshness: <strong>{formatStatus(state)}</strong>
                      </span>
                      <span>
                        Check Status:{" "}
                        {formatStatus(record.freshness?.source_check_status)}
                      </span>
                      <span>
                        Check Interval:{" "}
                        {record.freshness?.source_check_interval_days ??
                          "Not set"}{" "}
                        days
                      </span>
                    </div>

                    <p>
                      <strong>Last Check Attempted:</strong>{" "}
                      {formatDateTime(record.freshness?.last_check_attempted_at)}
                    </p>

                    <p>
                      <strong>Last Successful Verification:</strong>{" "}
                      {formatDateTime(
                        record.freshness?.last_successful_verification_at
                      )}
                    </p>

                    {record.freshness?.source_check_error && (
                      <p className="error-message">
                        <strong>Recorded Check Error:</strong>{" "}
                        {record.freshness.source_check_error}
                      </p>
                    )}

                    {record.freshnessError && (
                      <p className="error-message">{record.freshnessError}</p>
                    )}

                    {record.source_url && (
                      <p>
                        <a
                          href={record.source_url}
                          target="_blank"
                          rel="noopener noreferrer"
                        >
                          Open Source Website
                        </a>
                      </p>
                    )}

                    {record.is_demo && (
                      <p className="panel-note">
                        Fictional demo opportunity. Do not treat this record as a
                        verified real listing.
                      </p>
                    )}
                  </article>
                );
              })}
            </div>
          </section>
        )}

        <footer>
          AI Life-Admin Navigator <span>•</span> Development Version 0.5.0
        </footer>
      </main>
    </div>
  );
}

export default App;
