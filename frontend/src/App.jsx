
import { useEffect, useState } from "react";
import {
  checkBackendHealth,
  getOpportunities,
  getStudentProfile,
  getProfileCompleteness,
  checkEligibility,
} from "./api";
import "./App.css";

const DEMO_PROFILE_ID = "student-demo-001";

const navigation = [
  "Dashboard",
  "Discover Opportunities",
  "My Profile",
  "Eligibility",
  "Applications",
  "Source Monitoring",
];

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

        // Backend currently returns an array directly.
        // This also supports a wrapped response in the future.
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
      } catch (err) {
        if (!cancelled) {
          setError(
            "Unable to load opportunities. Please check the backend."
          );
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    loadOpportunities();

    return () => {
      cancelled = true;
    };
  }, [category, search]);

  useEffect(() => {
    if (activePage !== "My Profile" && activePage !== "Dashboard") {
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
      } catch (err) {
        if (!cancelled) {
          setProfileError(
            "Unable to load student profile. Please check the backend and demo profile."
          );
        }
      } finally {
        if (!cancelled) {
          setProfileLoading(false);
        }
      }
    }

    loadStudentProfile();

    return () => {
      cancelled = true;
    };
  }, [activePage]);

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
    } catch (err) {
      setEligibilityError(
        "Unable to check eligibility. Please check the backend and profile."
      );
    } finally {
      setEligibilityLoading(false);
    }
  }

  function renderEligibilityStatus(status) {
    if (!status) {
      return "Status unavailable";
    }

    return status;
  }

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
              className={
                activePage === item ? "nav-item active" : "nav-item"
              }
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
            <span className="breadcrumb">
              Workspace / {activePage}
            </span>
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
                  Discover opportunities, understand your eligibility,
                  and manage your applications in one place.
                </p>

                <button
                  className="nav-item active"
                  onClick={() =>
                    setActivePage("Discover Opportunities")
                  }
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
                <span>Eligible Opportunities</span>
                <h2>
                  {eligibilityResult?.eligibility_status === "Eligible"
                    ? 1
                    : 0}
                </h2>
                <p>Based on the latest eligibility check</p>
              </div>

              <div className="stat-card">
                <span>Applications</span>
                <h2>0</h2>
                <p>Tracking planned for M3</p>
              </div>

              <div className="stat-card">
                <span>Profile Completion</span>
                <h2>
                  {profileCompleteness?.completeness_percentage ?? 0}%
                </h2>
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
                    Opportunities are retrieved from the backend.
                    Open Discover Opportunities to explore the catalog.
                  </p>

                  <button
                    className="nav-item active"
                    onClick={() =>
                      setActivePage("Discover Opportunities")
                    }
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
                </div>

                <div className="application-row">
                  <span>Saved</span>
                  <strong>0</strong>
                </div>

                <div className="application-row">
                  <span>Preparing</span>
                  <strong>0</strong>
                </div>

                <div className="application-row">
                  <span>Submitted</span>
                  <strong>0</strong>
                </div>

                <div className="application-row">
                  <span>Accepted</span>
                  <strong>0</strong>
                </div>

                <p className="panel-note">
                  Application tracking will be implemented in M3.
                </p>
              </div>
            </section>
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
                <option value="educational_program">
                  Educational Programs
                </option>
              </select>
            </div>

            {loading && <p>Loading opportunities...</p>}

            {error && <p className="error-message">{error}</p>}

            {!loading && !error && opportunities.length === 0 && (
              <div className="empty-state">
                <div className="empty-icon">⌕</div>
                <h3>No opportunities found</h3>
                <p>Try changing your search or category filter.</p>
              </div>
            )}

            <div className="opportunity-list">
              {opportunities.map((opportunity) => (
                <article
                  className="opportunity-card"
                  key={opportunity.id}
                >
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
                </article>
              ))}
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

            {profileError && (
              <p className="error-message">{profileError}</p>
            )}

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

                    <p>
                      <strong>Country:</strong>{" "}
                      {studentProfile.country || "Not specified"}
                    </p>

                    <p>
                      <strong>State:</strong>{" "}
                      {studentProfile.state || "Not specified"}
                    </p>

                    <p>
                      <strong>Education Level:</strong>{" "}
                      {studentProfile.education_level || "Not specified"}
                    </p>

                    <p>
                      <strong>Degree:</strong>{" "}
                      {studentProfile.degree || "Not specified"}
                    </p>

                    <p>
                      <strong>Field of Study:</strong>{" "}
                      {studentProfile.field_of_study || "Not specified"}
                    </p>

                    <p>
                      <strong>Institution:</strong>{" "}
                      {studentProfile.institution || "Not specified"}
                    </p>

                    <p>
                      <strong>Current Year:</strong>{" "}
                      {studentProfile.current_year ?? "Not specified"}
                    </p>

                    <p>
                      <strong>Graduation Year:</strong>{" "}
                      {studentProfile.graduation_year ?? "Not specified"}
                    </p>

                    <p>
                      <strong>Academic Score:</strong>{" "}
                      {studentProfile.academic_score ?? "Not specified"}
                    </p>

                    <p>
                      <strong>Score Type:</strong>{" "}
                      {studentProfile.academic_score_type || "Not specified"}
                    </p>
                  </article>
                </div>

                <p className="panel-note">
                  This profile is currently a demo profile.
                  Profile editing can be added separately.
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

            {profileError && (
              <p className="error-message">{profileError}</p>
            )}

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
                {eligibilityLoading
                  ? "Checking..."
                  : "Check Eligibility"}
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
                  {eligibilityResult.opportunity_title ||
                    selectedOpportunity}
                </p>

                <p>
                  <strong>Overall Status:</strong>{" "}
                  {renderEligibilityStatus(
                    eligibilityResult.eligibility_status ||
                      eligibilityResult.overall_status ||
                      eligibilityResult.status
                  )}
                </p>

                <h4>Requirement Evaluation</h4>

                <ul>
                  {(eligibilityResult.requirement_results || []).map(
                    (item, index) => (
                      <li key={index}>
                        {item.field || item.field_name || "Requirement"}:{" "}
                        {item.status || item.result || "Evaluated"}
                      </li>
                    )
                  )}
                </ul>

                <h4>Failed Requirements</h4>

                <ul>
                  {(eligibilityResult.failed_requirements || []).map(
                    (item, index) => (
                      <li key={index}>
                        {typeof item === "string"
                          ? item
                          : JSON.stringify(item)}
                      </li>
                    )
                  )}
                </ul>

                <h4>Missing Information</h4>

                <ul>
                  {(eligibilityResult.missing_information ||
                    eligibilityResult.missing_info ||
                    []).map((item, index) => (
                    <li key={index}>
                      {typeof item === "string"
                        ? item
                        : JSON.stringify(item)}
                    </li>
                  ))}
                </ul>

                <h4>Uncertain Requirements</h4>

                <ul>
                  {(eligibilityResult.uncertain_requirements || []).map(
                    (item, index) => (
                      <li key={index}>
                        {typeof item === "string"
                          ? item
                          : JSON.stringify(item)}
                      </li>
                    )
                  )}
                </ul>
              </article>
            )}

            <p className="panel-note">
              Eligibility is evaluated using documented requirements.
              This checker does not submit applications or guarantee acceptance.
            </p>
          </section>
        )}

        {activePage !== "Dashboard" &&
          activePage !== "Discover Opportunities" &&
          activePage !== "My Profile" &&
          activePage !== "Eligibility" && (
            <section className="panel">
              <div className="empty-state">
                <h2>{activePage}</h2>
                <p>
                  This module will be implemented in a later milestone.
                </p>
              </div>
            </section>
          )}

        <footer>
          AI Life-Admin Navigator <span>•</span> Development Version 0.2.0
        </footer>
      </main>
    </div>
  );
}

export default App;
