# Mockers AI Media Buying Department: index

Built 21 Dec 2026 from `MOCKERS_AI_MEDIA_BUYING_MASTER_IMPLEMENTATION_v1.0.md`. Mode: **read-only analysis, draft proposals only.** Nothing on the store or any ad account was changed.

Start here: [IMPLEMENTATION_STATUS](system/IMPLEMENTATION_STATUS.md) · [ROOT CAUSE](mockers/MOCKERS_ROOT_CAUSE_ANALYSIS.md) · [REQUIRED DATA](mockers/MOCKERS_REQUIRED_DATA_AND_ACCESS.md)

## System and operations (`system/`)
1. [MEDIA_BUYING_SYSTEM](system/MEDIA_BUYING_SYSTEM.md) · 2. [SKILL_INVENTORY](system/SKILL_INVENTORY.md) · 3. [SKILL_ROUTING_MATRIX](system/SKILL_ROUTING_MATRIX.md) · 4. [SECURITY_SCAN_REPORT](system/SECURITY_SCAN_REPORT.md) · 5. [INSTALLATION_LOG](system/INSTALLATION_LOG.md) · 6. [VALIDATION_REPORT](system/VALIDATION_REPORT.md) · 7. [DAILY_MEDIA_BUYING_SOP](system/DAILY_MEDIA_BUYING_SOP.md) · 8. [WEEKLY_OPTIMISATION_SOP](system/WEEKLY_OPTIMISATION_SOP.md) · 9. [MOCKERS_MARKETING_CONTEXT](mockers/MOCKERS_MARKETING_CONTEXT.md) · 10. [PERFORMANCE_DASHBOARD_TEMPLATE](system/PERFORMANCE_DASHBOARD_TEMPLATE.md) · 11. [IMPLEMENTATION_STATUS](system/IMPLEMENTATION_STATUS.md) · 12. [ROLLBACK_AND_UPDATE_PROCEDURE](system/ROLLBACK_AND_UPDATE_PROCEDURE.md)

## Mockers audit and recovery (`mockers/`)
13. [EXISTING_KNOWLEDGE_AUDIT](mockers/MOCKERS_EXISTING_KNOWLEDGE_AUDIT.md) · 14. [HISTORICAL_META_ADS_AUDIT](mockers/MOCKERS_HISTORICAL_META_ADS_AUDIT.md) · 15. [ROOT_CAUSE_ANALYSIS](mockers/MOCKERS_ROOT_CAUSE_ANALYSIS.md) · 16. [PRODUCT_PERFORMANCE_MATRIX](mockers/MOCKERS_PRODUCT_PERFORMANCE_MATRIX.md) · 17. [CREATIVE_TESTING_MATRIX](mockers/MOCKERS_CREATIVE_TESTING_MATRIX.md) · 18. [PROFITABILITY_MODEL](mockers/MOCKERS_PROFITABILITY_MODEL.md) · 19. [MARKETING_DECISION_REGISTER](mockers/MOCKERS_MARKETING_DECISION_REGISTER.md) · 20. [30_DAY_RECOVERY_PLAN](mockers/MOCKERS_30_DAY_RECOVERY_PLAN.md) · 21. [REQUIRED_DATA_AND_ACCESS](mockers/MOCKERS_REQUIRED_DATA_AND_ACCESS.md)

Additional: [TIKTOK_ASSESSMENT](mockers/MOCKERS_TIKTOK_ASSESSMENT.md) · [claude.ai upload package](dist/claude-ai/README.md)

## Data and code
| Path | Contents |
|---|---|
| `data/` | PII-free aggregates and editable registers (CSV/JSON) |
| `private/` | Raw read-only extracts with order-level data. **Git-ignored. Never commit.** |
| `tools/shopify_readonly_extract.py` | Shopify orders, query-only (refuses mutations) |
| `tools/analyse_orders.py` | Builds `data/` from `private/` |
| `tests/` | Validation tests C, D, H (`python3 -m pytest media-buying/tests -q`) |
| `../.claude/skills/` | 58 skills: Claude Ads, 19 marketing skills, competitor-ad-spy, 4 `mockers-*` custom skills |
| `../.claude/product-marketing.md` | Shared brand context for all marketing skills |

## Refresh
```bash
SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 media-buying/tools/shopify_readonly_extract.py
```
```bash
python3 media-buying/tools/analyse_orders.py
```
