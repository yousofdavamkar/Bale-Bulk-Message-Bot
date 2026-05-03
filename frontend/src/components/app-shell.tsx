import { ReactNode } from "react";

const navigation = [
    { label: "Overview", hint: "Queue health and launch readiness" },
    { label: "Bots", hint: "Per-bot credentials, webhooks, throttles" },
    { label: "Imports", hint: "CSV/XLSX mapping, validation, dedupe" },
    { label: "Campaigns", hint: "Draft, test, launch, monitor" },
    { label: "Audit", hint: "Operator actions and compliance trail" },
];

export function AppShell({ children }: { children: ReactNode }) {
    return (
        <div className="app-shell">
            <aside className="sidebar">
                <div>
                    <p className="eyebrow">Bale Control Center</p>
                    <h1>Operator Console</h1>
                    <p className="muted">
                        Multi-bot messaging with consent, throttling, and auditability built in.
                    </p>
                </div>
                <nav className="nav-list" aria-label="Primary">
                    {navigation.map((item) => (
                        <div className="nav-card" key={item.label}>
                            <strong>{item.label}</strong>
                            <span>{item.hint}</span>
                        </div>
                    ))}
                </nav>
            </aside>
            <main className="content">{children}</main>
        </div>
    );
}
