export const importSummary = [
    {
        step: "Upload CSV/XLSX",
        note: "Store original file, hash it, and process rows asynchronously in Celery.",
    },
    {
        step: "Map identifiers",
        note: "Map bale_chat_id, phone_number, consent fields, and template variables separately.",
    },
    {
        step: "Preview and commit",
        note: "Show invalid rows, duplicates, missing chat IDs, and provider-specific send eligibility.",
    },
];
