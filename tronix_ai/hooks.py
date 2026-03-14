app_name = "tronix_ai"
app_title = "Tronix AI"
app_publisher = "Erptronix"
app_description = "Tronix AI — Intelligent ERP Assistant"
app_email = "admin@erptronix.com"
app_license = "MIT"
app_version = "1.0.0"

scheduler_events = {
    "daily": ["tronix_ai.tronix_ai.api.analytics.refresh_cache"]
}
