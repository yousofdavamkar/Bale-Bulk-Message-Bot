import { AppShell } from "@/components/app-shell";
import { botsSummary } from "@/features/bots/mock-data";
import { importSummary } from "@/features/imports/mock-data";
import { campaignSummary } from "@/features/campaigns/mock-data";

const highlights = [
    {
        label: "Supported now",
        value: "Bale Bot API",
        detail: "Requires known chat_id or channel username.",
    },
    {
        label: "Validate before enabling",
        value: "Bale Safir",
        detail: "Phone-number sending depends on business access and policy approval.",
    },
    {
        label: "Webhook mode",
        value: "Preferred",
        detail: "Use per-bot HTTPS webhooks, then offload processing to Celery.",
    },
];

export function DashboardPage() {
    return (
        <AppShell>
            <section className="hero-panel">
                <div>
                    <p className="eyebrow">MVP foundation</p>
                    <h2>Campaign orchestration for Bale operators</h2>
                    <p className="lede">
                        The UI is structured around compliant message operations: bot onboarding, recipient
                        import, campaign launch controls, and delivery observability.
                    </p>
                </div>
                <div className="hero-note">
                    <span>Constraint</span>
                    <strong>Do not treat phone numbers as Bot API recipients.</strong>
                    <p>
                        Contacts should store both phone numbers and Bale chat identifiers, with provider
                        selection deciding which path is valid.
                    </p>
                </div>
            </section>

            <section className="panel-grid three-up">
                {highlights.map((item) => (
                    <article className="metric-card" key={item.label}>
                        <span>{item.label}</span>
                        <strong>{item.value}</strong>
                        <p>{item.detail}</p>
                    </article>
                ))}
            </section>

            <section className="panel-grid two-up">
                <article className="panel">
                    <header className="panel-header">
                        <div>
                            <p className="eyebrow">Bots</p>
                            <h3>Credential and webhook posture</h3>
                        </div>
                    </header>
                    <ul className="stack-list">
                        {botsSummary.map((bot) => (
                            <li key={bot.name}>
                                <strong>{bot.name}</strong>
                                <span>{bot.provider}</span>
                                <p>{bot.note}</p>
                            </li>
                        ))}
                    </ul>
                </article>

                <article className="panel">
                    <header className="panel-header">
                        <div>
                            <p className="eyebrow">Imports</p>
                            <h3>Recipient ingestion workflow</h3>
                        </div>
                    </header>
                    <ul className="stack-list">
                        {importSummary.map((item) => (
                            <li key={item.step}>
                                <strong>{item.step}</strong>
                                <p>{item.note}</p>
                            </li>
                        ))}
                    </ul>
                </article>
            </section>

            <section className="panel">
                <header className="panel-header">
                    <div>
                        <p className="eyebrow">Campaigns</p>
                        <h3>Launch checklist</h3>
                    </div>
                </header>
                <div className="timeline">
                    {campaignSummary.map((item) => (
                        <div className="timeline-step" key={item.step}>
                            <strong>{item.step}</strong>
                            <p>{item.note}</p>
                        </div>
                    ))}
                </div>
            </section>
        </AppShell>
    );
}
