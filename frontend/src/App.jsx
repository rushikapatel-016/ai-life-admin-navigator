import { useEffect, useState } from "react";
import { checkBackendHealth } from "./api";
import "./App.css";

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

  useEffect(() => {
    checkBackendHealth()
      .then(() => setBackendStatus("Connected"))
      .catch(() => setBackendStatus("Disconnected"));
  }, []);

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
            <span className={backendStatus === "Connected" ? "status-dot" : "status-dot offline"} />
            Backend {backendStatus}
          </div>
        </header>

        <section className="welcome">
          <div>
            <span className="eyebrow">YOUR NEXT OPPORTUNITY STARTS HERE</span>
            <h2>Build your future with clarity.</h2>
            <p>
              Discover opportunities, understand your eligibility,
              and manage your applications in one place.
            </p>
          </div>
          <div className="welcome-symbol">✦</div>
        </section>

        <section className="stats-grid">
          <div className="stat-card">
            <span>Opportunities Found</span>
            <h2>0</h2>
            <p>Catalog not connected yet</p>
          </div>

          <div className="stat-card">
            <span>Eligible Opportunities</span>
            <h2>0</h2>
            <p>Based on your student profile</p>
          </div>

          <div className="stat-card">
            <span>Applications</span>
            <h2>0</h2>
            <p>Tracked in your workspace</p>
          </div>

          <div className="stat-card">
            <span>Profile Completion</span>
            <h2>0%</h2>
            <p>Student profile not configured</p>
          </div>
        </section>

        <section className="content-grid">
          <div className="panel opportunities-panel">
            <div className="panel-heading">
              <div>
                <h2>Opportunity Discovery</h2>
                <p>Explore pathways for your academic and career growth.</p>
              </div>
              <span className="tag">Coming in M1</span>
            </div>

            <div className="empty-state">
              <div className="empty-icon">⌕</div>
              <h3>Your opportunity catalog is being prepared.</h3>
              <p>
                Scholarships, internships, competitions, and educational
                programs will appear here once source collection is implemented.
              </p>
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

            <p className="panel-note">Application tracking will be implemented in M3.</p>
          </div>
        </section>

        <footer>
          AI Life-Admin Navigator <span>•</span> Development Version 0.1.0
        </footer>
      </main>
    </div>
  );
}

export default App;